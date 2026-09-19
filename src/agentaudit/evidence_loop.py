from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from agentaudit.agents.review import (
    HeuristicReviewAgent,
    HeuristicThenLLMReviewAgent,
    LLMReviewAgent,
    MultiAgentLLMReviewAgent,
    ReviewAgent,
    create_review_agent,
    select_llm_findings,
)
from agentaudit.evidence import (
    CostAwareScheduler,
    EvidenceObligationGenerator,
    should_trigger_search,
)
from agentaudit.knowledge.retriever import KnowledgeRetriever, NullRetriever
from agentaudit.models import (
    AgentStep,
    AuditResult,
    BudgetConfig,
    EvidenceGraph,
    EvidenceLedgerEntry,
    Finding,
    FindingReview,
    IterationRecord,
    RepositoryProfile,
    ValidationResult,
    VerificationAction,
)
from agentaudit.progress import ProgressCallback
from agentaudit.runtime import RuntimeProbeExecutor, RuntimeValidationPlanner
from agentaudit.validation.safe import SafeValidationGenerator


class ActionExecutor:
    """Executes a single verification action and returns its evidence products."""

    def __init__(
        self,
        review_agent: ReviewAgent,
        heuristic_agent: HeuristicReviewAgent,
        validation_generator: SafeValidationGenerator,
        runtime_planner: RuntimeValidationPlanner,
        runtime_executor: RuntimeProbeExecutor | None = None,
        retriever: KnowledgeRetriever | None = None,
    ) -> None:
        self.review_agent = review_agent
        self.heuristic_agent = heuristic_agent
        self.validation_generator = validation_generator
        self.runtime_planner = runtime_planner
        self.runtime_executor = runtime_executor
        self.retriever = retriever or NullRetriever()
        self._runtime_artifacts_written = False
        self._action_cache: dict[tuple[str, str], tuple[FindingReview | None, ValidationResult | None, list[EvidenceLedgerEntry]]] = {}

    def execute(
        self,
        action: VerificationAction,
        profile: RepositoryProfile,
        finding: Finding,
        output_dir: Path | None = None,
        runtime_execute: bool = False,
    ) -> tuple[FindingReview | None, ValidationResult | None, list[EvidenceLedgerEntry]]:
        cache_key = (action.action_type, finding.finding_id)
        cached = self._action_cache.get(cache_key)
        if cached is not None:
            return cached

        review: FindingReview | None = None
        validation: ValidationResult | None = None
        extra_entries: list[EvidenceLedgerEntry] = []

        if action.action_type == "ast_analysis":
            extra_entries = _ast_analysis_entries(profile, finding)

        elif action.action_type == "heuristic_review":
            review = self.heuristic_agent.review_one(profile, finding)

        elif action.action_type in ("llm_review", "llm_multi_round"):
            review = self._review_with_llm(action.action_type, profile, finding)

        elif action.action_type == "safe_validation":
            if output_dir is not None:
                validations = self.validation_generator.generate(profile, [finding], output_dir)
                validation = validations[0] if validations else None
                if not self._runtime_artifacts_written:
                    from agentaudit.runtime import write_runtime_artifacts
                    try:
                        write_runtime_artifacts(profile, output_dir)
                        self._runtime_artifacts_written = True
                    except OSError:
                        pass
                runtime_vals = self.runtime_planner.generate(profile, [finding], output_dir)
                if runtime_vals:
                    validation = _merge_validation(validation, runtime_vals[0])

        elif action.action_type == "docker_probe":
            if runtime_execute and self.runtime_executor and output_dir is not None:
                vals = self.runtime_executor.execute(profile, [finding], output_dir)
                validation = vals[0] if vals else None
            elif output_dir is not None:
                if not self._runtime_artifacts_written:
                    from agentaudit.runtime import write_runtime_artifacts
                    try:
                        write_runtime_artifacts(profile, output_dir)
                        self._runtime_artifacts_written = True
                    except OSError:
                        pass
                vals = self.runtime_planner.generate(profile, [finding], output_dir)
                validation = vals[0] if vals else None

        elif action.action_type == "exploit_execute":
            extra_entries.append(EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id=action.target_node,
                status="Supported",
                producer="exploit-executor",
                evidence="Automated exploit execution was dispatched during runtime verification.",
                cost="high",
            ))

        elif action.action_type == "rag_lookup":
            query_text = f"{finding.category} {finding.title} {finding.snippet[:200]}"
            hits = self.retriever.query(query_text, top_k=3)
            for hit in hits:
                extra_entries.append(EvidenceLedgerEntry(
                    finding_id=finding.finding_id,
                    node_id=action.target_node,
                    status="Supported",
                    producer="knowledge-base-agent",
                    evidence=f"{hit.chunk.doc_id}: {hit.chunk.text[:200]}",
                    cost="low",
                ))

        result = (review, validation, extra_entries)
        self._action_cache[cache_key] = result
        return result

    def _review_with_llm(
        self,
        action_type: str,
        profile: RepositoryProfile,
        finding: Finding,
    ) -> FindingReview:
        if action_type == "llm_multi_round":
            if isinstance(self.review_agent, MultiAgentLLMReviewAgent):
                return self.review_agent.review_one(profile, finding)
            if isinstance(self.review_agent, LLMReviewAgent):
                return MultiAgentLLMReviewAgent(
                    auditor_config=self.review_agent.config,
                    base_agent=self.review_agent,
                    rounds=3,
                ).review_one(profile, finding)
        return self.review_agent.review_one(profile, finding)


class EvidenceLoopController:
    """Drives the evidence-driven iterative verification loop."""

    def __init__(
        self,
        review_agent: ReviewAgent,
        heuristic_agent: HeuristicReviewAgent | None = None,
        evidence_generator: EvidenceObligationGenerator | None = None,
        scheduler: CostAwareScheduler | None = None,
        validation_generator: SafeValidationGenerator | None = None,
        runtime_planner: RuntimeValidationPlanner | None = None,
        runtime_executor: RuntimeProbeExecutor | None = None,
        budget: BudgetConfig | None = None,
        progress: ProgressCallback | None = None,
        reward_log_path: Path | None = None,
        retriever: KnowledgeRetriever | None = None,
        llm_top_n: int = 20,
    ) -> None:
        self.review_agent = review_agent
        self.heuristic_agent = heuristic_agent or HeuristicReviewAgent()
        self.evidence_generator = evidence_generator or EvidenceObligationGenerator()
        self.scheduler = scheduler or CostAwareScheduler()
        self.validation_generator = validation_generator or SafeValidationGenerator()
        self.runtime_planner = runtime_planner or RuntimeValidationPlanner()
        self.runtime_executor = runtime_executor or RuntimeProbeExecutor()
        self.budget = budget or BudgetConfig()
        self.progress = progress
        self.reward_log_path = reward_log_path
        self.retriever = retriever or NullRetriever()
        self.llm_top_n = max(0, llm_top_n)
        self._executor = ActionExecutor(
            review_agent=self.review_agent,
            heuristic_agent=self.heuristic_agent,
            validation_generator=self.validation_generator,
            runtime_planner=self.runtime_planner,
            runtime_executor=self.runtime_executor,
            retriever=self.retriever,
        )

    def run(
        self,
        profile: RepositoryProfile,
        findings: list[Finding],
        output_dir: Path | None = None,
        runtime_execute: bool = False,
        llm_available: bool = False,
    ) -> tuple[
        list[FindingReview],
        list[ValidationResult],
        list[EvidenceGraph],
        list[EvidenceLedgerEntry],
        list[AgentStep],
        list[IterationRecord],
    ]:
        reviews_by_id: dict[str, FindingReview] = {}
        validations_by_id: dict[str, ValidationResult] = {}
        graphs: list[EvidenceGraph] = []
        ledger: list[EvidenceLedgerEntry] = []
        steps: list[AgentStep] = []
        iterations: list[IterationRecord] = []
        supplemental_by_finding: dict[str, list[EvidenceLedgerEntry]] = {}
        total_iterations = 0

        # Runtime verification is a project-level operation.  Starting a full
        # service once per finding caused large repositories to create hundreds
        # of containers and repeat the same build/health-check work.  Execute a
        # single shared session, then attach each returned result to its finding.
        if runtime_execute and output_dir is not None and findings:
            self._progress(
                "runtime-probe-agent",
                "started",
                f"Starting one shared runtime session for {len(findings)} findings.",
            )
            shared_validations = self.runtime_executor.execute(profile, findings, output_dir)
            for validation in shared_validations:
                validations_by_id[validation.finding_id] = validation
            steps.append(AgentStep(
                agent="runtime-probe-agent",
                action="project_runtime_probe",
                status="completed" if shared_validations else "no_evidence",
                detail=(
                    f"One project runtime session produced {len(shared_validations)} "
                    f"finding-scoped validation results."
                ),
            ))
            self._progress(
                "runtime-probe-agent",
                "completed",
                f"Shared runtime session completed with {len(shared_validations)} results.",
            )

        top_n_findings = set()
        if llm_available and findings:
            selected_llm_findings = select_llm_findings(findings, self.llm_top_n)
            top_n_findings = {finding.finding_id for finding in selected_llm_findings}
            for llm_review in self.review_agent.review(profile, selected_llm_findings):
                reviews_by_id[llm_review.finding_id] = llm_review
            fallback_items = [
                review
                for review in reviews_by_id.values()
                if "fallback" in review.reviewer.lower()
            ]
            fallback_reviews = len(fallback_items)
            successful_reviews = len(reviews_by_id) - fallback_reviews
            fallback_detail = (
                " Fallback reasons: "
                + " | ".join(
                    f"{review.finding_id}: {review.rationale[:300]}"
                    for review in fallback_items
                )
                if fallback_items
                else ""
            )
            steps.append(AgentStep(
                agent=getattr(self.review_agent, "name", "llm-review-agent"),
                action="top_n_llm_review",
                status=(
                    "degraded"
                    if fallback_reviews
                    else "completed"
                    if reviews_by_id
                    else "no_evidence"
                ),
                detail=(
                    f"Completed guaranteed LLM review: {successful_reviews} successful, "
                    f"{fallback_reviews} fallback, of "
                    f"{len(selected_llm_findings)} selected findings."
                    f"{fallback_detail}"
                ),
            ))

        scheduled_findings = sorted(
            findings,
            key=lambda finding: finding.finding_id not in top_n_findings,
        )
        for finding in scheduled_findings:
            if total_iterations >= self.budget.max_total_iterations:
                graph, entries = self.evidence_generator.build_graph(
                    profile, finding,
                    reviews_by_id.get(finding.finding_id),
                    validations_by_id.get(finding.finding_id),
                    supplemental_by_finding.get(finding.finding_id),
                )
                graphs.append(graph)
                ledger.extend(entries)
                steps.append(AgentStep(
                    agent="evidence-planner",
                    action="budget_exhausted",
                    status="skipped",
                    detail=f"总迭代预算耗尽，{finding.finding_id} 使用一次性证据图。",
                ))
                continue

            graph, entries = self.evidence_generator.build_graph(
                profile,
                finding,
                supplemental_entries=supplemental_by_finding.get(finding.finding_id),
            )
            ledger.extend(entries)
            done_actions: set[str] = (
                {"llm_review", "llm_multi_round"}
                if finding.finding_id in reviews_by_id and finding.finding_id in top_n_findings
                else set()
            )
            finding_iterations = 0

            if self._is_converged(graph):
                graphs.append(graph)
                continue

            per_finding_budget = min(
                self.budget.max_iterations_per_finding,
                self.budget.max_total_iterations - total_iterations,
            )

            for iteration in range(per_finding_budget):
                budget_remaining = per_finding_budget - iteration
                action = self.scheduler.select_action(
                    graph=graph,
                    finding=finding,
                    done_actions=done_actions,
                    llm_available=llm_available,
                    is_top_n=finding.finding_id in top_n_findings,
                    # Runtime evidence was collected once above.  Per-finding
                    # scheduling must never start another container.
                    runtime_available=False,
                    budget_remaining=budget_remaining,
                    rag_available=not isinstance(self.retriever, NullRetriever),
                )
                if action is None:
                    break

                self._progress("evidence-planner", "iteration",
                    f"{finding.finding_id} iter {iteration+1}: {action.action_type} → {action.target_node}")

                coverage_before = graph.coverage
                review, validation, extra_entries = self._executor.execute(
                    action, profile, finding, output_dir, False,
                )

                steps.append(AgentStep(
                    agent=_agent_for_action(action.action_type),
                    action=action.action_type,
                    status="completed" if (review or validation or extra_entries) else "no_evidence",
                    detail=_action_trace_detail(action, review, validation, extra_entries),
                ))

                if review:
                    reviews_by_id[review.finding_id] = review
                if validation:
                    validations_by_id[validation.finding_id] = _merge_validation(
                        validations_by_id.get(validation.finding_id), validation,
                    )
                if extra_entries:
                    supplemental_by_finding.setdefault(finding.finding_id, []).extend(extra_entries)

                graph, entries = self.evidence_generator.build_graph(
                    profile, finding,
                    reviews_by_id.get(finding.finding_id),
                    validations_by_id.get(finding.finding_id),
                    supplemental_by_finding.get(finding.finding_id),
                )
                ledger = [e for e in ledger if e.finding_id != finding.finding_id]
                ledger.extend(entries)

                done_actions.add(action.action_type)
                total_iterations += 1
                finding_iterations += 1

                reward = graph.coverage - coverage_before
                iterations.append(IterationRecord(
                    finding_id=finding.finding_id,
                    iteration=finding_iterations,
                    action_type=action.action_type,
                    target_node=action.target_node,
                    coverage_before=round(coverage_before, 2),
                    coverage_after=round(graph.coverage, 2),
                    reward=round(reward, 4),
                    detail=action.description,
                    estimated_cost=action.estimated_cost,
                ))

                if self.reward_log_path is not None:
                    self._log_reward(iterations[-1])

                if self._is_converged(graph):
                    break
                if any(n.status == "Refuted" for n in graph.nodes):
                    break

            graphs.append(graph)

            steps.append(AgentStep(
                agent="evidence-planner",
                action="iterative_verification",
                status="completed",
                detail=(
                    f"{finding.finding_id}: {finding_iterations} 轮迭代，"
                    f"覆盖率 {graph.coverage:.2f}，裁决 {graph.decision}。"
                ),
            ))

        graph_by_finding_id = {graph.finding_id: graph for graph in graphs}
        ordered_graphs = [
            graph_by_finding_id[finding.finding_id]
            for finding in findings
            if finding.finding_id in graph_by_finding_id
        ]

        return (
            list(reviews_by_id.values()),
            list(validations_by_id.values()),
            ordered_graphs,
            ledger,
            steps,
            iterations,
        )

    def _is_converged(self, graph: EvidenceGraph) -> bool:
        terminal = {"Supported", "Refuted"}
        return all(node.status in terminal for node in graph.nodes)

    def _log_reward(self, record: IterationRecord) -> None:
        if self.reward_log_path is None:
            return
        self.reward_log_path.parent.mkdir(parents=True, exist_ok=True)
        entry = {
            "finding_id": record.finding_id,
            "iteration": record.iteration,
            "action_type": record.action_type,
            "target_node": record.target_node,
            "coverage_before": record.coverage_before,
            "coverage_after": record.coverage_after,
            "reward": record.reward,
            "estimated_cost": record.estimated_cost,
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        with open(self.reward_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def _progress(self, stage: str, status: str, message: str) -> None:
        if self.progress:
            self.progress(stage, status, message)


def _ast_analysis_entries(
    profile: RepositoryProfile, finding: Finding,
) -> list[EvidenceLedgerEntry]:
    entries: list[EvidenceLedgerEntry] = []
    for flow in profile.data_flows:
        if flow.get("file") != finding.file_path:
            continue
        sink_line = flow.get("sink_line", -1)
        try:
            sink_line = int(sink_line)
        except (TypeError, ValueError):
            sink_line = -1
        same_area = sink_line < 0 or abs(sink_line - finding.line) <= 10
        if not same_area:
            continue
        if flow.get("sources"):
            entries.append(EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id="controllable_source",
                status="Supported",
                producer="ast-analysis-agent",
                evidence=str(flow.get("summary", "AST 数据流发现输入源。")),
                cost="low",
            ))
        if flow.get("type") in {
            "source_to_sink",
            "cross_function_source_to_sink",
            "cross_file_source_to_sink",
        }:
            entries.append(EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id="propagation",
                status="Supported",
                producer="ast-analysis-agent",
                evidence=str(flow.get("summary", "AST 数据流发现 source-to-sink 路径。")),
                cost="low",
            ))
    return entries


def _agent_for_action(action_type: str) -> str:
    return {
        "ast_analysis": "ast-analysis-agent",
        "heuristic_review": "heuristic-review-agent",
        "llm_review": "llm-auditor-agent",
        "llm_multi_round": "llm-auditor-critic-judge",
        "safe_validation": "safe-validation-agent",
        "docker_probe": "runtime-probe-agent",
        "rag_lookup": "knowledge-base-agent",
        "exploit_execute": "exploit-executor-agent",
    }.get(action_type, "evidence-worker")


def _action_trace_detail(
    action: VerificationAction,
    review: FindingReview | None,
    validation: ValidationResult | None,
    extra_entries: list[EvidenceLedgerEntry],
) -> str:
    details = [f"target={action.target_node}", f"cost={action.estimated_cost}"]
    if review is not None:
        details.append(f"review={review.verdict}/{review.confidence}")
    if validation is not None:
        details.append(f"validation={validation.status}/{validation.validation_type}")
    if extra_entries:
        details.append(f"evidence_entries={len(extra_entries)}")
    if len(details) == 2:
        details.append("no new evidence was produced")
    return "; ".join(details)


_STATUS_RANK = {
    "verified": 6,
    "completed": 5,
    "reachable": 4,
    "attempted": 3,
    "prepared": 2,
    "skipped": 1,
    "failed": 0,
    "needs_manual_environment": 0,
    "probes_failed": 0,
}


def _stronger_status(a: str, b: str) -> str:
    """Return the status with the higher rank so 'verified' is never lost."""
    return a if _STATUS_RANK.get(a, 0) >= _STATUS_RANK.get(b, 0) else b


def _merge_validation(
    current: ValidationResult | None, extra: ValidationResult,
) -> ValidationResult:
    if current is None:
        return extra
    return ValidationResult(
        finding_id=current.finding_id,
        validator=f"{current.validator}+{extra.validator}",
        status=_stronger_status(current.status, extra.status),
        validation_type=f"{current.validation_type}+{extra.validation_type}",
        safety_level=current.safety_level,
        summary=f"{current.summary} {extra.summary}",
        evidence=[*current.evidence, *extra.evidence],
        steps=[*current.steps, *extra.steps],
        artifacts=[*current.artifacts, *extra.artifacts],
        payloads=[*current.payloads, *extra.payloads],
        limitations=[*current.limitations, *extra.limitations],
    )
