from __future__ import annotations

import math
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from agentaudit.evidence import CostAwareScheduler, EvidenceObligationGenerator
from agentaudit.evidence_loop import ActionExecutor
from agentaudit.models import (
    BeamSearchResult,
    BudgetConfig,
    EvidenceGraph,
    EvidenceLedgerEntry,
    Finding,
    FindingReview,
    RepositoryProfile,
    ValidationResult,
    VerificationAction,
)
from agentaudit.progress import ProgressCallback


@dataclass
class _BeamNode:
    graph: EvidenceGraph
    path: list[VerificationAction]
    reward: float
    done_actions: set[str]
    review: FindingReview | None = None
    validation: ValidationResult | None = None
    supplemental_entries: list[EvidenceLedgerEntry] = field(default_factory=list)


class BeamSearchVerifier:
    def __init__(
        self,
        executor: ActionExecutor,
        evidence_generator: EvidenceObligationGenerator | None = None,
        scheduler: CostAwareScheduler | None = None,
        beam_width: int = 3,
        max_depth: int = 4,
        progress: ProgressCallback | None = None,
    ) -> None:
        self.executor = executor
        self.evidence_generator = evidence_generator or EvidenceObligationGenerator()
        self.scheduler = scheduler or CostAwareScheduler()
        self.beam_width = beam_width
        self.max_depth = max_depth
        self.progress = progress

    def search(
        self,
        profile: RepositoryProfile,
        finding: Finding,
        initial_graph: EvidenceGraph,
        initial_review: FindingReview | None = None,
        initial_validation: ValidationResult | None = None,
        output_dir: Path | None = None,
        runtime_execute: bool = False,
        llm_available: bool = False,
        is_top_n: bool = False,
    ) -> tuple[BeamSearchResult, list[EvidenceLedgerEntry], FindingReview | None, ValidationResult | None]:
        initial_done: set[str] = set()
        beam: list[_BeamNode] = [_BeamNode(
            graph=initial_graph,
            path=[],
            reward=0.0,
            done_actions=initial_done,
            review=initial_review,
            validation=initial_validation,
        )]

        depth_reached = 0

        for depth in range(self.max_depth):
            depth_reached = depth + 1
            candidates: list[_BeamNode] = []

            for node in beam:
                if _is_converged(node.graph):
                    candidates.append(node)
                    continue

                available = self._available_actions(
                    node.graph, finding, node.done_actions,
                    llm_available, is_top_n, runtime_execute,
                    self.max_depth - depth,
                )
                if not available:
                    candidates.append(node)
                    continue

                for action in available:
                    self._progress("beam-search", "expand",
                        f"{finding.finding_id} d{depth+1}: {action.action_type}")

                    review, validation, extra = self.executor.execute(
                        action, profile, finding, output_dir, runtime_execute,
                    )
                    merged_review = review or node.review
                    merged_validation = validation or node.validation
                    supplemental_entries = [*node.supplemental_entries, *extra]

                    new_graph, entries = self.evidence_generator.build_graph(
                        profile,
                        finding,
                        merged_review,
                        merged_validation,
                        supplemental_entries,
                    )

                    reward_delta = _compute_reward(node.graph, new_graph, action)
                    new_done = node.done_actions | {action.action_type}

                    candidates.append(_BeamNode(
                        graph=new_graph,
                        path=node.path + [action],
                        reward=node.reward + reward_delta,
                        done_actions=new_done,
                        review=merged_review,
                        validation=merged_validation,
                        supplemental_entries=supplemental_entries,
                    ))

            candidates.sort(key=lambda n: n.reward, reverse=True)
            beam = candidates[: self.beam_width]

            if all(_is_converged(n.graph) for n in beam):
                break

        best = beam[0]
        result = BeamSearchResult(
            finding_id=finding.finding_id,
            converged=_is_converged(best.graph),
            best_path=best.path,
            best_reward=round(best.reward, 4),
            best_coverage=best.graph.coverage,
            best_decision=best.graph.decision,
            iterations=depth_reached,
        )
        return result, best.supplemental_entries, best.review, best.validation

    def _available_actions(
        self,
        graph: EvidenceGraph,
        finding: Finding,
        done_actions: set[str],
        llm_available: bool,
        is_top_n: bool,
        runtime_available: bool,
        budget_remaining: int,
    ) -> list[VerificationAction]:
        actions: list[VerificationAction] = []
        seen = set()
        for _ in range(6):
            action = self.scheduler.select_action(
                graph=graph,
                finding=finding,
                done_actions=done_actions | seen,
                llm_available=llm_available,
                is_top_n=is_top_n,
                runtime_available=runtime_available,
                budget_remaining=budget_remaining,
            )
            if action is None:
                break
            seen.add(action.action_type)
            actions.append(action)
        return actions

    def _progress(self, stage: str, status: str, message: str) -> None:
        if self.progress:
            self.progress(stage, status, message)


def _is_converged(graph: EvidenceGraph) -> bool:
    terminal = {"Supported", "Refuted"}
    return all(node.status in terminal for node in graph.nodes)


def _compute_reward(
    old_graph: EvidenceGraph,
    new_graph: EvidenceGraph,
    action: VerificationAction,
) -> float:
    coverage_gain = new_graph.coverage - old_graph.coverage
    old_supported = sum(1 for n in old_graph.nodes if n.status == "Supported")
    new_supported = sum(1 for n in new_graph.nodes if n.status == "Supported")
    confidence_delta = new_supported - old_supported

    became_refuted = any(
        n.status == "Refuted"
        for n in new_graph.nodes
        if n.status not in {"Refuted"}
        and any(o.node_id == n.node_id and o.status != "Refuted" for o in old_graph.nodes)
    )

    poc_success = 1.0 if action.action_type == "docker_probe" and new_graph.coverage > old_graph.coverage else 0.0
    cost_penalty = {"low": 0.5, "medium": 1.5, "high": 3.0}.get(action.estimated_cost, 1.0)
    false_positive_penalty = 5.0 if became_refuted else 0.0

    return (
        coverage_gain * 10.0
        + confidence_delta * 5.0
        + poc_success * 20.0
        - cost_penalty
        - false_positive_penalty
    )


# ---------------------------------------------------------------------------
# MCTS Verifier
# ---------------------------------------------------------------------------

UCT_C = 1.4142


@dataclass
class _MCTSNode:
    graph: EvidenceGraph
    action: VerificationAction | None
    parent: "_MCTSNode | None" = None
    children: list["_MCTSNode"] = field(default_factory=list)
    visits: int = 0
    total_reward: float = 0.0
    done_actions: set[str] = field(default_factory=set)
    review: FindingReview | None = None
    validation: ValidationResult | None = None
    untried: list[VerificationAction] = field(default_factory=list)
    supplemental_entries: list[EvidenceLedgerEntry] = field(default_factory=list)


class MCTSVerifier:
    def __init__(
        self,
        executor: ActionExecutor,
        evidence_generator: EvidenceObligationGenerator | None = None,
        scheduler: CostAwareScheduler | None = None,
        simulations: int = 20,
        max_depth: int = 4,
        progress: ProgressCallback | None = None,
    ) -> None:
        self.executor = executor
        self.evidence_generator = evidence_generator or EvidenceObligationGenerator()
        self.scheduler = scheduler or CostAwareScheduler()
        self.simulations = simulations
        self.max_depth = max_depth
        self.progress = progress

    def search(
        self,
        profile: RepositoryProfile,
        finding: Finding,
        initial_graph: EvidenceGraph,
        initial_review: FindingReview | None = None,
        initial_validation: ValidationResult | None = None,
        output_dir: Path | None = None,
        runtime_execute: bool = False,
        llm_available: bool = False,
        is_top_n: bool = False,
    ) -> tuple[BeamSearchResult, list[EvidenceLedgerEntry], FindingReview | None, ValidationResult | None]:
        root = _MCTSNode(
            graph=initial_graph,
            action=None,
            done_actions=set(),
            review=initial_review,
            validation=initial_validation,
        )
        root.untried = self._expandable_actions(
            initial_graph, finding, set(), llm_available, is_top_n, runtime_execute, self.max_depth,
        )

        best_leaf = root
        best_reward = -float("inf")

        for sim in range(self.simulations):
            node = self._select(root)
            depth = self._depth(node)

            if depth >= self.max_depth or _is_converged(node.graph) or not node.untried:
                reward = self._evaluate(node)
                self._backpropagate(node, reward)
                if reward > best_reward:
                    best_reward = reward
                    best_leaf = node
                continue

            action = node.untried.pop(0)
            self._progress("mcts", "expand",
                f"{finding.finding_id} sim {sim+1} d{depth+1}: {action.action_type}")

            review, validation, extra = self.executor.execute(
                action, profile, finding, output_dir, runtime_execute,
            )
            merged_review = review or node.review
            merged_validation = validation or node.validation
            supplemental_entries = [*node.supplemental_entries, *extra]

            new_graph, entries = self.evidence_generator.build_graph(
                profile,
                finding,
                merged_review,
                merged_validation,
                supplemental_entries,
            )

            child = _MCTSNode(
                graph=new_graph,
                action=action,
                parent=node,
                done_actions=node.done_actions | {action.action_type},
                review=merged_review,
                validation=merged_validation,
                supplemental_entries=supplemental_entries,
            )
            child.untried = self._expandable_actions(
                new_graph, finding, child.done_actions,
                llm_available, is_top_n, runtime_execute, self.max_depth - depth - 1,
            )
            node.children.append(child)

            reward = self._evaluate(child)
            self._backpropagate(child, reward)

            if reward > best_reward:
                best_reward = reward
                best_leaf = child

            if _is_converged(child.graph):
                break

        best_path = self._path_actions(best_leaf)
        result = BeamSearchResult(
            finding_id=finding.finding_id,
            converged=_is_converged(best_leaf.graph),
            best_path=best_path,
            best_reward=round(best_reward, 4),
            best_coverage=best_leaf.graph.coverage,
            best_decision=best_leaf.graph.decision,
            iterations=self.simulations,
        )
        return result, best_leaf.supplemental_entries, best_leaf.review, best_leaf.validation

    def _select(self, root: _MCTSNode) -> _MCTSNode:
        node = root
        while node.children and not node.untried:
            node = max(node.children, key=lambda c: self._uct(node, c))
            if _is_converged(node.graph):
                return node
        return node

    def _uct(self, parent: _MCTSNode, child: _MCTSNode) -> float:
        if child.visits == 0:
            return float("inf")
        exploit = child.total_reward / child.visits
        explore = UCT_C * math.sqrt(math.log(parent.visits + 1) / child.visits)
        return exploit + explore

    def _expandable_actions(
        self,
        graph: EvidenceGraph,
        finding: Finding,
        done_actions: set[str],
        llm_available: bool,
        is_top_n: bool,
        runtime_available: bool,
        budget_remaining: int,
    ) -> list[VerificationAction]:
        actions: list[VerificationAction] = []
        seen = set()
        for _ in range(6):
            action = self.scheduler.select_action(
                graph=graph, finding=finding, done_actions=done_actions | seen,
                llm_available=llm_available, is_top_n=is_top_n,
                runtime_available=runtime_available, budget_remaining=budget_remaining,
            )
            if action is None:
                break
            seen.add(action.action_type)
            actions.append(action)
        return actions

    def _evaluate(self, node: _MCTSNode) -> float:
        parent_graph = node.parent.graph if node.parent else node.graph
        action = node.action
        if action is None:
            return node.graph.coverage * 10.0
        return _compute_reward(parent_graph, node.graph, action)

    def _backpropagate(self, node: _MCTSNode, reward: float) -> None:
        while node is not None:
            node.visits += 1
            node.total_reward += reward
            node = node.parent

    def _depth(self, node: _MCTSNode) -> int:
        depth = 0
        while node.parent is not None:
            depth += 1
            node = node.parent
        return depth

    def _path_actions(self, node: _MCTSNode) -> list[VerificationAction]:
        path: list[VerificationAction] = []
        while node is not None and node.action is not None:
            path.append(node.action)
            node = node.parent
        path.reverse()
        return path

    def _progress(self, stage: str, status: str, message: str) -> None:
        if self.progress:
            self.progress(stage, status, message)
