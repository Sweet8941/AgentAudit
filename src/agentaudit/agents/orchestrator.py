from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from agentaudit.agents.review import (
    HeuristicReviewAgent,
    HeuristicThenLLMReviewAgent,
    ReviewAgent,
    create_review_agent,
    select_llm_findings,
)
from agentaudit.agents.state_machine import AuditStateMachine, AuditState, CheckpointStore
from agentaudit.budget import LLMBudgetLedger
from agentaudit.evidence import CostAwareScheduler, EvidenceObligationGenerator, should_trigger_search
from agentaudit.evidence_loop import EvidenceLoopController
from agentaudit.knowledge.memory import query_audit_memory, write_audit_memory, rebuild_faiss_index_if_available
from agentaudit.knowledge.retriever import KnowledgeRetriever, NullRetriever
from agentaudit.models import (
    AgentStep,
    AuditResult,
    BudgetConfig,
    EvidenceGraph,
    EvidenceLedgerEntry,
    IterationRecord,
    BeamSearchResult,
    ValidationResult,
)
from agentaudit.progress import ProgressCallback
from agentaudit.repository import analyze_repository
from agentaudit.runtime import RuntimeProbeExecutor, RuntimeValidationPlanner
from agentaudit.scanners.runner import run_scanners
from agentaudit.search import BeamSearchVerifier, MCTSVerifier
from agentaudit.validation.safe import SafeValidationGenerator

ConfirmCallback = Callable[[str, dict[str, Any]], bool]

LINEAR_MODES = {"fast", "ci"}
ITERATIVE_MODES = {"standard", "deep", "research", "manual"}


class OrchestratorAgent:
    name = "orchestrator-agent"

    def __init__(
        self,
        review_agent: ReviewAgent | None = None,
        evidence_generator: EvidenceObligationGenerator | None = None,
        scheduler: CostAwareScheduler | None = None,
        validation_generator: SafeValidationGenerator | None = None,
        runtime_validator: RuntimeValidationPlanner | None = None,
        runtime_executor: RuntimeProbeExecutor | None = None,
        progress: ProgressCallback | None = None,
        budget: BudgetConfig | None = None,
        reward_log_path: Path | None = None,
        confirm: ConfirmCallback | None = None,
        retriever: KnowledgeRetriever | None = None,
        checkpoint_dir: Path | None = None,
        budget_soft: float = 120.0,
        budget_hard: float = 150.0,
        llm_budget_ledger: LLMBudgetLedger | None = None,
    ) -> None:
        self.review_agent = review_agent or create_review_agent()
        self.evidence_generator = evidence_generator or EvidenceObligationGenerator()
        self.scheduler = scheduler or CostAwareScheduler()
        self.validation_generator = validation_generator or SafeValidationGenerator()
        self.runtime_validator = runtime_validator or RuntimeValidationPlanner()
        self.runtime_executor = runtime_executor or RuntimeProbeExecutor()
        self.progress = progress
        self.budget = budget or BudgetConfig()
        self.reward_log_path = reward_log_path
        self.confirm = confirm
        self.retriever = retriever or NullRetriever()
        self._state_machine = AuditStateMachine()
        self._checkpoint_store = CheckpointStore(checkpoint_dir) if checkpoint_dir else None
        self.llm_budget_ledger = llm_budget_ledger or LLMBudgetLedger(
            soft_limit_cny=budget_soft,
            hard_limit_cny=budget_hard,
            log_path=reward_log_path.parent / "llm-usage.jsonl" if reward_log_path else None,
        )

    def audit(
        self,
        target_path: Path,
        scanner_names: list[str] | None = None,
        mode: str = "standard",
        review: bool = True,
        validate: bool = True,
        output_dir: Path | None = None,
        runtime_execute: bool = False,
        llm_available: bool = False,
        resume: bool = False,
        include_tests: bool = False,
    ) -> AuditResult:
        steps: list[AgentStep] = []

        if resume and self._checkpoint_store:
            saved = self._checkpoint_store.load()
            if saved:
                self._state_machine = AuditStateMachine(saved)
                self._progress("orchestrator-agent", "resumed",
                    f"Resumed audit from stage {saved.stage} for {saved.target_path}.")
            else:
                self._progress("orchestrator-agent", "warning",
                    "No checkpoint found; starting fresh audit.")

        self._transition("RECON", agent="orchestrator-agent", output_summary="Starting repository reconnaissance")
        self._save_checkpoint(str(target_path))

        memory_hits = query_audit_memory(target_path)
        if memory_hits:
            latest = memory_hits[-1]
            confirmed = len(latest.get("confirmed_findings", []))
            rejected = len(latest.get("rejected_findings", []))
            pending = len(latest.get("pending_findings", []))
            self._progress(
                "memory-agent", "retrieved",
                f"Retrieved historical audit memory: {confirmed + rejected + pending} findings from {latest.get('scan_timestamp', 'unknown')}. "
                f"Confirmed: {confirmed}, Rejected: {rejected}, Pending: {pending}.",
            )
            steps.append(AgentStep(
                agent="memory-agent", action="audit_memory_retrieved", status="completed",
                detail=f"检索到历史审计记忆: {confirmed} 已确认, {rejected} 已排除, {pending} 待验证 (来自 {latest.get('scan_timestamp', 'unknown')[:19]}).",
            ))
        else:
            steps.append(AgentStep(
                agent="memory-agent", action="audit_memory_retrieved", status="skipped",
                detail="未检索到该项目的审计历史记忆。",
            ))

        self._progress("recon-agent", "started", f"Analyzing repository {target_path}.")
        profile = analyze_repository(target_path)
        self._progress(
            "recon-agent",
            "completed",
            f"Detected {len(profile.source_files)} source files, {len(profile.entry_points)} entry points, languages={profile.languages}.",
        )
        runtime = profile.runtime or {}
        steps.append(
            AgentStep(
                agent="recon-agent",
                action="repository_analysis",
                status="completed",
                detail=(
                    f"识别 {len(profile.source_files)} 个源码文件、"
                    f"{len(profile.dependency_files)} 个依赖文件、"
                    f"{len(profile.entry_points)} 个入口点。"
                ),
            )
        )
        steps.append(
            AgentStep(
                agent="runtime-agent",
                action="startup_detection",
                status="completed" if runtime.get("kind") != "unknown" else "needs_manual_config",
                detail=(
                    f"运行时: {runtime.get('kind', 'unknown')} / {runtime.get('framework', 'unknown')}; "
                    f"启动命令: {runtime.get('start_command') or '未识别'}; "
                    f"Docker: {'可用' if runtime.get('docker_available') else '未在 PATH 或常见位置发现'}"
                ),
            )
        )

        findings, scanner_results, filtering_stats, quality_findings = run_scanners(
            profile,
            scanner_names,
            mode=mode,
            progress=self.progress,
            artifact_dir=output_dir,
            include_tests=include_tests,
        )
        self._transition("SCANNING", agent="scanner-agent", output_summary=f"Static scan produced {len(findings)} candidate findings")
        self._state_machine.record_findings([f.finding_id for f in findings])
        self._save_checkpoint(str(target_path))
        steps.append(
            AgentStep(
                agent="scanner-agent",
                action="static_scan",
                status="completed",
                detail=f"产生 {len(findings)} 个候选风险。",
            )
        )

        if self.confirm and findings:
            if not self.confirm("proceed_to_review", {"findings_count": len(findings), "mode": mode}):
                graphs, ledger = [], []
                for finding in findings:
                    graph, entries = self.evidence_generator.build_graph(profile, finding)
                    graphs.append(graph)
                    ledger.extend(entries)
                return AuditResult(
                    profile=profile, findings=findings, scanner_results=scanner_results,
                    reviews=[], validations=[], evidence_graphs=graphs, evidence_ledger=ledger,
                    agent_steps=steps, mode=mode, iterations=[], search_results=[],
                    quality_findings=quality_findings, filtering_stats=filtering_stats,
                )

        use_iterative = mode in ITERATIVE_MODES and review and validate

        if use_iterative:
            self._transition("REVIEWING", agent="verifier-agent", output_summary="Starting iterative evidence-driven review")
            reviews, validations, graphs, ledger, loop_steps, iterations, search_results = (
                self._run_iterative_flow(
                    profile, findings, scanner_results, output_dir, runtime_execute, llm_available, mode,
                )
            )
            self._transition("EVIDENCE", agent="evidence-planner", output_summary=f"Evidence graphs built: {len(graphs)}, ledger entries: {len(ledger)}")
            self._save_checkpoint(str(target_path))
            steps.extend(loop_steps)
        else:
            self._transition("REVIEWING", agent="verifier-agent", output_summary="Starting linear review flow")
            reviews, validations, graphs, ledger, iterations, search_results = (
                self._run_linear_flow(
                    profile, findings, review, validate, output_dir, runtime_execute,
                )
            )
            self._transition("EVIDENCE", agent="evidence-planner", output_summary=f"Evidence graphs built: {len(graphs)}, ledger entries: {len(ledger)}")
            self._save_checkpoint(str(target_path))
            steps.extend(self._linear_evidence_steps(profile, findings, graphs, ledger, review, validations, runtime_execute))

        steps.append(
            AgentStep(
                agent="report-agent",
                action="structured_report",
                status="ready",
                detail="审计结果已具备 JSON、Markdown、HTML 报告所需数据。",
            )
        )

        self._transition("REPORTING", agent="report-agent", output_summary="Generating structured audit report")
        self._transition("COMPLETED", agent="orchestrator-agent", output_summary="Audit pipeline finished")
        self._save_checkpoint(str(target_path))

        llm_budget_summary = self.llm_budget_ledger.summary() if self.llm_budget_ledger else {}

        try:
            memory_path = write_audit_memory(AuditResult(
                profile=profile, findings=findings, scanner_results=scanner_results,
                reviews=reviews, validations=validations, evidence_graphs=graphs,
                evidence_ledger=ledger, agent_steps=steps, mode=mode,
                iterations=iterations, search_results=search_results,
                quality_findings=quality_findings, filtering_stats=filtering_stats,
                llm_budget=llm_budget_summary,
                transition_log=self._state_machine.state.transition_log,
                memory_hits=memory_hits,
            ))
            self._progress("memory-agent", "completed", f"Audit memory saved to {memory_path}")
        except Exception as exc:
            self._progress("memory-agent", "warning", f"Failed to write audit memory: {exc}")

        try:
            if rebuild_faiss_index_if_available():
                self._progress("memory-agent", "completed", "FAISS knowledge index rebuilt with audit memory.")
        except Exception:
            pass

        return AuditResult(
            profile=profile,
            findings=findings,
            scanner_results=scanner_results,
            reviews=reviews,
            validations=validations,
            evidence_graphs=graphs,
            evidence_ledger=ledger,
            agent_steps=steps,
            mode=mode,
            iterations=iterations,
            search_results=search_results,
            quality_findings=quality_findings,
            filtering_stats=filtering_stats,
            llm_budget=llm_budget_summary,
            transition_log=self._state_machine.state.transition_log,
            memory_hits=memory_hits,
        )

    def _run_iterative_flow(
        self,
        profile,
        findings,
        scanner_results,
        output_dir: Path | None,
        runtime_execute: bool,
        llm_available: bool,
        mode: str,
    ):
        llm_agent = _unwrap_llm_agent(self.review_agent)
        heuristic_agent = HeuristicReviewAgent()

        budget = self.budget

        loop = EvidenceLoopController(
            review_agent=llm_agent or heuristic_agent,
            heuristic_agent=heuristic_agent,
            evidence_generator=self.evidence_generator,
            scheduler=self.scheduler,
            validation_generator=self.validation_generator,
            runtime_planner=self.runtime_validator,
            runtime_executor=self.runtime_executor,
            budget=budget,
            progress=self.progress,
            reward_log_path=self.reward_log_path,
            retriever=self.retriever,
            llm_top_n=getattr(self.review_agent, "top_n", 20),
        )

        self._progress("evidence-planner", "started",
            f"Iterative evidence loop for {len(findings)} findings (budget: {budget.max_iterations_per_finding}/finding, {budget.max_total_iterations} total).")

        reviews, validations, graphs, ledger, loop_steps, iterations = loop.run(
            profile, findings, output_dir, runtime_execute, llm_available,
        )

        self._progress("evidence-planner", "completed",
            f"Iterative loop done: {len(iterations)} iterations, {len(reviews)} reviews, {len(validations)} validations.")

        search_results: list[BeamSearchResult] = []
        if budget.enable_search and budget.search_mode != "none" and findings:
            search_results = self._run_search(
                profile, findings, graphs, ledger, reviews, validations,
                output_dir, runtime_execute, llm_available, budget,
            )

        return reviews, validations, graphs, ledger, loop_steps, iterations, search_results

    def _run_search(
        self,
        profile,
        findings,
        graphs: list[EvidenceGraph],
        ledger: list[EvidenceLedgerEntry],
        reviews,
        validations,
        output_dir: Path | None,
        runtime_execute: bool,
        llm_available: bool,
        budget: BudgetConfig,
    ) -> list[BeamSearchResult]:
        from agentaudit.evidence_loop import ActionExecutor

        review_by_id = {r.finding_id: r for r in reviews}
        validation_by_id = {v.finding_id: v for v in validations}
        graph_by_id = {g.finding_id: g for g in graphs}

        llm_agent = _unwrap_llm_agent(self.review_agent) or HeuristicReviewAgent()
        executor = ActionExecutor(
            review_agent=llm_agent,
            heuristic_agent=HeuristicReviewAgent(),
            validation_generator=self.validation_generator,
            runtime_planner=self.runtime_validator,
            runtime_executor=self.runtime_executor,
        )

        beam_verifier: BeamSearchVerifier | None = None
        mcts_verifier: MCTSVerifier | None = None

        if budget.search_mode in ("beam", "mcts"):
            beam_verifier = BeamSearchVerifier(
                executor=executor,
                evidence_generator=self.evidence_generator,
                scheduler=self.scheduler,
                beam_width=budget.beam_width,
                max_depth=budget.beam_max_depth,
                progress=self.progress,
            )
        if budget.search_mode == "mcts":
            mcts_verifier = MCTSVerifier(
                executor=executor,
                evidence_generator=self.evidence_generator,
                scheduler=self.scheduler,
                simulations=budget.mcts_simulations,
                max_depth=budget.mcts_max_depth,
                progress=self.progress,
            )

        eligible = [
            finding for finding in findings
            if (graph := graph_by_id.get(finding.finding_id)) is not None
            and should_trigger_search(finding, graph)
        ]
        selected = select_llm_findings(eligible, budget.max_search_findings)
        if len(eligible) > len(selected):
            self._progress(
                "evidence-planner", "search-capped",
                f"Finite-depth search capped at {len(selected)} of {len(eligible)} eligible candidates.",
            )

        results: list[BeamSearchResult] = []
        for finding in selected:
            graph = graph_by_id[finding.finding_id]

            # --- Beam phase (for "beam" mode, or first phase of "mcts" mode) ---
            beam_result: BeamSearchResult | None = None
            if beam_verifier is not None:
                self._progress("beam-search", "started",
                    f"Beam Search for {finding.finding_id} (severity={finding.severity}, coverage={graph.coverage:.2f}).")

                beam_result, beam_entries, beam_review, beam_validation = beam_verifier.search(
                    profile, finding, graph,
                    initial_review=review_by_id.get(finding.finding_id),
                    initial_validation=validation_by_id.get(finding.finding_id),
                    output_dir=output_dir,
                    # The iterative loop already ran the one shared project
                    # runtime session. Search reuses that validation evidence.
                    runtime_execute=False,
                    llm_available=llm_available,
                    is_top_n=True,
                )

                self._progress("beam-search", "completed",
                    f"{finding.finding_id}: {'converged' if beam_result.converged else 'not converged'}, "
                    f"reward={beam_result.best_reward}, coverage={beam_result.best_coverage:.2f}, "
                    f"path={[a.action_type for a in beam_result.best_path]}.")

            # --- MCTS phase ---
            # For "mcts" mode: always run MCTS (on original graph, not beam result)
            # For "beam" mode: run MCTS only if beam did not converge
            need_mcts = mcts_verifier is not None and (
                budget.search_mode == "mcts"
                or (budget.search_mode == "beam" and beam_result is not None and not beam_result.converged)
            )

            if need_mcts and mcts_verifier is not None:
                self._progress("mcts", "started",
                    f"MCTS for {finding.finding_id} (severity={finding.severity}, coverage={graph.coverage:.2f}).")

                mcts_result, mcts_entries, mcts_review, mcts_validation = mcts_verifier.search(
                    profile, finding, graph,
                    initial_review=review_by_id.get(finding.finding_id),
                    initial_validation=validation_by_id.get(finding.finding_id),
                    output_dir=output_dir,
                    runtime_execute=False,
                    llm_available=llm_available,
                    is_top_n=True,
                )

                self._progress("mcts", "completed",
                    f"{finding.finding_id}: {'converged' if mcts_result.converged else 'not converged'}, "
                    f"reward={mcts_result.best_reward}, coverage={mcts_result.best_coverage:.2f}, "
                    f"path={[a.action_type for a in mcts_result.best_path]}.")

                selected_entries = mcts_entries
                selected_review = mcts_review
                selected_validation = mcts_validation
                if beam_result is not None:
                    if mcts_result.best_coverage > beam_result.best_coverage or (
                        mcts_result.best_coverage == beam_result.best_coverage
                        and mcts_result.best_reward > beam_result.best_reward
                    ):
                        results.append(mcts_result)
                    else:
                        results.append(beam_result)
                        selected_entries = beam_entries
                        selected_review = beam_review
                        selected_validation = beam_validation
                else:
                    results.append(mcts_result)
            elif beam_result is not None:
                results.append(beam_result)
                selected_entries = beam_entries
                selected_review = beam_review
                selected_validation = beam_validation
            else:
                selected_entries = []
                selected_review = None
                selected_validation = None

            if selected_review is not None:
                review_by_id[finding.finding_id] = selected_review
            if selected_validation is not None:
                validation_by_id[finding.finding_id] = selected_validation
            if selected_entries or selected_review is not None or selected_validation is not None:
                updated_graph, updated_entries = self.evidence_generator.build_graph(
                    profile,
                    finding,
                    review_by_id.get(finding.finding_id),
                    validation_by_id.get(finding.finding_id),
                    selected_entries,
                )
                for index, existing in enumerate(graphs):
                    if existing.finding_id == finding.finding_id:
                        graphs[index] = updated_graph
                        break
                ledger[:] = [entry for entry in ledger if entry.finding_id != finding.finding_id]
                ledger.extend(updated_entries)

        reviews[:] = list(review_by_id.values())
        validations[:] = list(validation_by_id.values())
        return results

    def _run_linear_flow(
        self,
        profile,
        findings,
        review: bool,
        validate: bool,
        output_dir: Path | None,
        runtime_execute: bool,
    ):
        if review:
            self._progress("verifier-agent", "started", f"{self.review_agent.name} reviewing {len(findings)} finding(s).")
        reviews = self.review_agent.review(profile, findings) if review else []
        if review:
            self._progress("verifier-agent", "completed", f"Review finished with {len(reviews)} review record(s).")

        validations: list[ValidationResult] = []
        if validate and output_dir is not None:
            self._progress("poc-agent", "started", "Generating safe validation artifacts and runtime plan.")
            safe_validations = self.validation_generator.generate(profile, findings, output_dir)
            runtime_validations = self.runtime_validator.generate(profile, findings, output_dir)
            validations = _merge_validations(safe_validations, runtime_validations)
            if runtime_execute:
                self._progress("runtime-validator", "started", "Building and probing Docker runtime.")
                execution_validations = self.runtime_executor.execute(profile, findings, output_dir)
                validations = _merge_validations(validations, execution_validations)
            self._progress("poc-agent", "completed", f"Generated {len(validations)} validation record(s).")

        review_by_id = {r.finding_id: r for r in reviews}
        validation_by_id = {v.finding_id: v for v in validations}
        graphs: list[EvidenceGraph] = []
        ledger: list[EvidenceLedgerEntry] = []
        for finding in findings:
            graph, entries = self.evidence_generator.build_graph(
                profile, finding,
                review_by_id.get(finding.finding_id),
                validation_by_id.get(finding.finding_id),
            )
            graphs.append(graph)
            ledger.extend(entries)

        return reviews, validations, graphs, ledger, [], []

    def _linear_evidence_steps(
        self, profile, findings, graphs, ledger, review, validations, runtime_execute,
    ) -> list[AgentStep]:
        steps: list[AgentStep] = []
        scheduled_actions = sum(
            len(self.scheduler.next_actions(g, f))
            for g, f in zip(graphs, findings)
        )
        steps.append(AgentStep(
            agent="verifier-agent",
            action="independent_review",
            status="completed" if review else "skipped",
            detail=f"使用 {self.review_agent.name} 复核 {len(graphs)} 个候选风险。",
        ))
        steps.append(AgentStep(
            agent="poc-agent",
            action="safe_validation_artifacts",
            status="completed" if validations else "skipped",
            detail=f"生成 {len(validations)} 个非破坏性验证工件。",
        ))
        steps.append(AgentStep(
            agent="runtime-validator",
            action="real_service_reachability",
            status=_runtime_status(validations, runtime_execute),
            detail=(
                "生成 Docker 运行包和真实业务入口 HTTP 探测计划。"
                if not runtime_execute
                else "已尝试 Docker 构建、容器启动、端口等待、HTTP 探测、日志采集和容器回收。"
            ),
        ))
        steps.append(AgentStep(
            agent="evidence-planner",
            action="obligation_graph_and_cost_schedule",
            status="completed",
            detail=f"构建 {len(graphs)} 张证据义务图，规划 {scheduled_actions} 个后续补证动作。",
        ))
        return steps

    def _progress(self, stage: str, status: str, message: str) -> None:
        if self.progress:
            self.progress(stage, status, message)

    def _transition(self, target_stage: str, agent: str = "", output_summary: str = "") -> None:
        from_stage = self._state_machine.stage
        try:
            self._state_machine.transition_to(target_stage)
        except ValueError:
            pass
        if from_stage != target_stage:
            self._state_machine.log_transition(
                agent=agent or target_stage.lower(),
                output_summary=output_summary or f"{from_stage} -> {target_stage}",
            )

    def _save_checkpoint(self, target_path: str) -> None:
        if self._checkpoint_store:
            self._state_machine.state.target_path = target_path
            self._checkpoint_store.save(self._state_machine.state)


def _unwrap_llm_agent(review_agent: ReviewAgent) -> ReviewAgent | None:
    if isinstance(review_agent, HeuristicThenLLMReviewAgent):
        return review_agent.llm_agent
    if isinstance(review_agent, (HeuristicReviewAgent,)):
        return None
    return review_agent


def _merge_validations(
    safe_validations: list[ValidationResult],
    runtime_validations: list[ValidationResult],
) -> list[ValidationResult]:
    merged: dict[str, ValidationResult] = {item.finding_id: item for item in safe_validations}
    for runtime_validation in runtime_validations:
        current = merged.get(runtime_validation.finding_id)
        if current is None:
            merged[runtime_validation.finding_id] = runtime_validation
            continue
        merged[runtime_validation.finding_id] = ValidationResult(
            finding_id=current.finding_id,
            validator=f"{current.validator}+{runtime_validation.validator}",
            status=_merged_validation_status(current.status, runtime_validation.status),
            validation_type=f"{current.validation_type}+{runtime_validation.validation_type}",
            safety_level=current.safety_level,
            summary=f"{current.summary} {runtime_validation.summary}",
            evidence=[*current.evidence, *runtime_validation.evidence],
            steps=[*current.steps, *runtime_validation.steps],
            artifacts=[*current.artifacts, *runtime_validation.artifacts],
            payloads=[*current.payloads, *runtime_validation.payloads],
            limitations=[*current.limitations, *runtime_validation.limitations],
        )
    return list(merged.values())


_MERGE_STATUS_RANK = {
    "verified": 6,
    "completed": 5,
    "reachable": 4,
    "attempted": 3,
    "prepared": 2,
    "skipped": 1,
    "failed": 0,
    "probes_failed": 0,
    "needs_manual_environment": 0,
}


def _merged_validation_status(current_status: str, next_status: str) -> str:
    a = _MERGE_STATUS_RANK.get(current_status, -1)
    b = _MERGE_STATUS_RANK.get(next_status, -1)
    if a < 0 or b < 0:
        if "verified" in {current_status, next_status}:
            return "verified"
        if "failed" in {current_status, next_status}:
            return "failed"
        return current_status if a >= b else next_status
    return current_status if a >= b else next_status


def _runtime_status(validations: list[ValidationResult], runtime_execute: bool) -> str:
    if runtime_execute and any("runtime-probe-executor" in v.validator for v in validations):
        if any(v.status == "completed" and "runtime-probe-executor" in v.validator for v in validations):
            return "completed"
        if any(v.status == "failed" and "runtime-probe-executor" in v.validator for v in validations):
            return "failed"
        return "skipped"
    if any("runtime-validation-planner" in v.validator for v in validations):
        return "prepared"
    return "skipped"
