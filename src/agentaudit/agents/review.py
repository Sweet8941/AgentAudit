from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

from agentaudit.config import LLMConfig, load_llm_config, load_role_llm_config
from agentaudit.llm import LLMError, OpenAICompatibleClient
from agentaudit.models import Finding, FindingReview, RepositoryProfile


@dataclass(frozen=True)
class FindingContext:
    finding: Finding
    code_context: str


class ReviewAgent(Protocol):
    name: str

    def review(self, profile: RepositoryProfile, findings: list[Finding]) -> list[FindingReview]:
        ...


class HeuristicReviewAgent:
    name = "heuristic-review-agent"

    def review(self, profile: RepositoryProfile, findings: list[Finding]) -> list[FindingReview]:
        return [self.review_one(profile, finding) for finding in findings]

    def review_one(self, profile: RepositoryProfile, finding: Finding) -> FindingReview:
        category = finding.category.lower()
        snippet = finding.snippet.lower()

        if "secret" in category:
            return _review(
                finding,
                "likely_true_positive",
                "High",
                "代码位置同时包含敏感变量名和非空字面量，应作为高优先级凭据泄露候选处理。",
                [
                    f"扫描器 `{finding.scanner}` 在 `{finding.file_path}:{finding.line}` 报告密钥类风险。",
                    "代码片段出现 key、secret、token、password 等敏感命名模式。",
                    "即使是测试凭据，也应避免保留类似真实凭据形态的数据。",
                ],
                [
                    "确认该值是真实生产、测试还是第三方服务凭据。",
                    "检查提交历史中是否存在同类凭据泄露。",
                    "如凭据可能有效，立即轮换并迁移到环境变量或密钥管理系统。",
                ],
                ["文档示例或假凭据可能造成误报，但仍建议使用明显占位符。"],
                "保持原始严重等级。",
            )

        if "sql injection" in category:
            has_interpolation = any(token in snippet for token in ["f\"", "f'", "+", ".format(", "%"])
            verdict = "likely_true_positive" if has_interpolation else "needs_manual_review"
            return _review(
                finding,
                verdict,
                "Medium",
                "SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。",
                [
                    f"发现 SQL 执行点 `{finding.file_path}:{finding.line}`。",
                    "查询语句疑似由字符串插值、拼接或格式化生成。",
                    "若拼接变量可由外部请求控制，则存在注入风险。",
                ],
                [
                    "追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。",
                    "构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。",
                    "改为参数化查询后重新扫描，确认风险消失。",
                ],
                ["如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。"],
                "确认外部可控后保持 High，否则降为 Medium 或记录为待确认。",
            )

        if "command injection" in category:
            has_concat = any(token in snippet for token in ["+", ".format(", "%", "f\"", "f'"])
            verdict = "likely_true_positive" if has_concat else "needs_manual_review"
            return _review(
                finding,
                verdict,
                "Medium",
                "命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。",
                [
                    f"发现命令执行 API 调用 `{finding.file_path}:{finding.line}`。",
                    "命令字符串疑似包含动态拼接内容。",
                    "若动态内容来自外部输入，攻击者可能追加额外命令或改变参数语义。",
                ],
                [
                    "追踪命令参数来源，确认是否来自请求参数、表单、配置文件或 CLI。",
                    "在本地沙箱使用 harmless payload，例如追加 `echo audit_test`，验证是否会改变命令行为。",
                    "改用参数数组调用并关闭 shell 后，再确认 payload 不再改变命令行语义。",
                ],
                ["如果参数经过严格白名单校验，或命令 API 未启用 shell，风险可能降低。"],
                "外部可控且启用 shell 时保持 High；内部常量或白名单输入可降级。",
            )

        if "path traversal" in category:
            return _review(
                finding,
                "needs_manual_review",
                "Medium",
                "文件路径由请求或参数构造，需要确认是否被限制在预期目录内。",
                [
                    f"发现文件访问点 `{finding.file_path}:{finding.line}`。",
                    "路径参数疑似包含外部输入。",
                    "若缺少路径规范化和根目录约束，可能造成任意文件读取或写入。",
                ],
                [
                    "确认路径来源和目标基础目录。",
                    "检查是否使用 resolve、realpath 或等价方式阻止 `..` 逃逸。",
                    "使用本地临时目录构造 `../secret.txt` 这类无害载荷验证约束是否生效。",
                ],
                ["如果路径值来自内部枚举或已做严格映射，可能是误报。"],
                "确认外部可控且可逃逸基础目录后提升为 High。",
            )

        if "dependency vulnerability" in category:
            return _review(
                finding,
                "likely_true_positive",
                "High",
                "依赖漏洞来自公开漏洞数据库，通常需要纳入治理，再结合运行环境判断实际暴露面。",
                [
                    f"依赖清单 `{finding.file_path}` 中出现受影响组件。",
                    "扫描结果包含漏洞编号或安全公告别名。",
                    "受影响版本需要升级或记录补偿控制。",
                ],
                [
                    "确认运行环境是否实际安装该依赖版本。",
                    "查看漏洞公告中的修复版本和受影响范围。",
                    "升级依赖后重新运行依赖扫描。",
                ],
                ["如果依赖仅用于开发环境，或受影响功能未启用，运行时风险可能降低。"],
                "保持原始等级，最终等级结合可达性和部署环境调整。",
            )

        if "unsafe evaluation" in category:
            return _review(
                finding,
                "needs_manual_review",
                "Medium",
                "动态执行函数危险性较高，但需要确认执行内容是否外部可控。",
                [
                    f"发现动态执行函数 `{finding.file_path}:{finding.line}`。",
                    "动态执行会放大输入污染、模板注入和配置篡改风险。",
                ],
                [
                    "追踪 eval/exec 的输入来源。",
                    "确认是否存在沙箱隔离、白名单 AST 校验或固定表达式集合。",
                    "用安全解析器或显式分支替换动态执行。",
                ],
                ["固定内部表达式或受限 DSL 可能降低风险，但仍需说明安全边界。"],
                "外部可控时保持 High；固定内部输入可降为 Medium。",
            )

        return _review(
            finding,
            "needs_manual_review",
            "Low",
            "当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。",
            [
                f"扫描器 `{finding.scanner}` 在 `{finding.file_path}:{finding.line}` 报告候选风险。",
                "需要结合调用链、输入来源和运行环境继续判断。",
            ],
            [
                "读取上下文代码，识别数据来源、传播路径和危险 sink。",
                "确认是否存在校验、编码、鉴权或沙箱边界。",
                "生成最小无害复现步骤并记录结果。",
            ],
            ["缺少调用链和输入来源时，不应直接判定为真实漏洞。"],
            "暂不调整，等待人工或 LLM 复核。",
        )


class LLMReviewAgent:
    name = "llm-review-agent"

    def __init__(
        self,
        config: LLMConfig,
        fallback: HeuristicReviewAgent | None = None,
        client: OpenAICompatibleClient | None = None,
        budget_ledger: Any = None,
    ) -> None:
        self.config = config
        self.fallback = fallback or HeuristicReviewAgent()
        self.client = client or OpenAICompatibleClient(config, budget_ledger=budget_ledger)

    def review(self, profile: RepositoryProfile, findings: list[Finding]) -> list[FindingReview]:
        return [self.review_one(profile, finding) for finding in findings]

    def review_one(self, profile: RepositoryProfile, finding: Finding) -> FindingReview:
        fallback_review = self.fallback.review_one(profile, finding)
        context = build_finding_context(profile, finding, radius=10)
        try:
            response = self.client.chat_json(
                system_prompt=build_llm_system_prompt(),
                user_prompt=build_llm_review_prompt(profile, context),
            )
            review = parse_llm_review(finding, response.content, self.name)
            return FindingReview(
                finding_id=review.finding_id,
                reviewer=f"{self.name}:{self.config.model}",
                verdict=review.verdict,
                confidence=review.confidence,
                rationale=review.rationale,
                evidence_chain=review.evidence_chain,
                validation_plan=review.validation_plan,
                false_positive_notes=review.false_positive_notes,
                risk_adjustment=review.risk_adjustment,
            )
        except (LLMError, ValueError, json.JSONDecodeError) as exc:
            return FindingReview(
                finding_id=fallback_review.finding_id,
                reviewer=f"{self.name}:fallback",
                verdict=fallback_review.verdict,
                confidence=fallback_review.confidence,
                rationale=f"LLM 复核失败，已回退到启发式判断。失败原因：{exc}",
                evidence_chain=fallback_review.evidence_chain,
                validation_plan=fallback_review.validation_plan,
                false_positive_notes=fallback_review.false_positive_notes,
                risk_adjustment=fallback_review.risk_adjustment,
            )


class MultiAgentLLMReviewAgent:
    name = "multi-agent-llm-review-agent"

    def __init__(
        self,
        auditor_config: LLMConfig,
        critic_config: LLMConfig | None = None,
        judge_config: LLMConfig | None = None,
        rounds: int = 3,
        base_agent: LLMReviewAgent | None = None,
        critic_client: OpenAICompatibleClient | None = None,
        judge_client: OpenAICompatibleClient | None = None,
        budget_ledger: Any = None,
    ) -> None:
        self.auditor_config = auditor_config
        self.critic_config = critic_config or auditor_config
        self.judge_config = judge_config or auditor_config
        self.rounds = max(1, rounds)
        self.base_agent = base_agent or LLMReviewAgent(auditor_config, budget_ledger=budget_ledger)
        self.critic_client = critic_client or OpenAICompatibleClient(self.critic_config, budget_ledger=budget_ledger)
        self.judge_client = judge_client or OpenAICompatibleClient(self.judge_config, budget_ledger=budget_ledger)
        self.budget_ledger = budget_ledger

    def review(self, profile: RepositoryProfile, findings: list[Finding]) -> list[FindingReview]:
        return [self.review_one(profile, finding) for finding in findings]

    def review_one(self, profile: RepositoryProfile, finding: Finding) -> FindingReview:
        first = self.base_agent.review_one(profile, finding)
        if first.reviewer.endswith(":fallback"):
            return first

        # One complete cycle is Auditor -> Critic -> Judge.  Keep the original
        # one-cycle path below for backwards-compatible reports; additional
        # configured cycles must perform real extra adversarial adjudication.
        if self.rounds > 1:
            return self._review_additional_cycles(profile, finding, first)

        context = build_finding_context(profile, finding, radius=14)
        try:
            critique_response = self.critic_client.chat_json(
                system_prompt=build_llm_system_prompt(),
                user_prompt=build_llm_critique_prompt(profile, context, first),
            )
            critique = parse_llm_review(finding, critique_response.content, self.name)

            final_response = self.judge_client.chat_json(
                system_prompt=build_llm_system_prompt(),
                user_prompt=build_llm_final_prompt(profile, context, first, critique),
            )
            final = parse_llm_review(finding, final_response.content, self.name)
            return FindingReview(
                finding_id=finding.finding_id,
                reviewer=(
                    f"{self.name}:auditor={self.auditor_config.model};"
                    f"critic={self.critic_config.model};judge={self.judge_config.model};rounds={self.rounds}"
                ),
                verdict=final.verdict,
                confidence=final.confidence,
                rationale=final.rationale,
                evidence_chain=[
                    "第一轮判断: " + first.rationale,
                    "第二轮质疑: " + critique.rationale,
                    *final.evidence_chain,
                ],
                validation_plan=final.validation_plan,
                false_positive_notes=[*critique.false_positive_notes, *final.false_positive_notes],
                risk_adjustment=final.risk_adjustment,
            )
        except (LLMError, ValueError, json.JSONDecodeError) as exc:
            return FindingReview(
                finding_id=first.finding_id,
                reviewer=f"{self.name}:fallback",
                verdict=first.verdict,
                confidence=first.confidence,
                rationale=f"多轮 LLM 复核未完成，保留第一轮结论。失败原因：{exc}",
                evidence_chain=first.evidence_chain,
                validation_plan=first.validation_plan,
                false_positive_notes=first.false_positive_notes,
                risk_adjustment=first.risk_adjustment,
            )

    def _review_additional_cycles(
        self,
        profile: RepositoryProfile,
        finding: Finding,
        first: FindingReview,
    ) -> FindingReview:
        """Run repeated Critic -> Judge refinement after the initial auditor pass."""
        context = build_finding_context(profile, finding, radius=14)
        current = first
        completed_cycles = 0
        evidence_chain = [f"Initial auditor assessment: {first.rationale}"]
        false_positive_notes = list(first.false_positive_notes)

        try:
            for cycle in range(1, self.rounds + 1):
                critique_response = self.critic_client.chat_json(
                    system_prompt=build_llm_system_prompt(),
                    user_prompt=build_llm_critique_prompt(profile, context, current),
                )
                critique = parse_llm_review(finding, critique_response.content, self.name)

                final_response = self.judge_client.chat_json(
                    system_prompt=build_llm_system_prompt(),
                    user_prompt=build_llm_final_prompt(profile, context, current, critique),
                )
                final = parse_llm_review(finding, final_response.content, self.name)
                completed_cycles = cycle
                evidence_chain.extend(
                    [
                        f"Cycle {cycle} critic assessment: {critique.rationale}",
                        f"Cycle {cycle} judge decision: {final.rationale}",
                        *final.evidence_chain,
                    ]
                )
                false_positive_notes.extend(critique.false_positive_notes)
                false_positive_notes.extend(final.false_positive_notes)
                current = FindingReview(
                    finding_id=finding.finding_id,
                    reviewer=(
                        f"{self.name}:auditor={self.auditor_config.model};"
                        f"critic={self.critic_config.model};judge={self.judge_config.model};rounds={self.rounds}"
                    ),
                    verdict=final.verdict,
                    confidence=final.confidence,
                    rationale=final.rationale,
                    evidence_chain=list(evidence_chain),
                    validation_plan=final.validation_plan,
                    false_positive_notes=list(false_positive_notes),
                    risk_adjustment=final.risk_adjustment,
                )
        except (LLMError, ValueError, json.JSONDecodeError) as exc:
            return FindingReview(
                finding_id=current.finding_id,
                reviewer=f"{self.name}:partial-fallback;completed_cycles={completed_cycles}",
                verdict=current.verdict,
                confidence=current.confidence,
                rationale=(
                    f"Multi-agent refinement stopped after {completed_cycles} completed cycles: {exc}. "
                    f"Retaining the latest completed conclusion. {current.rationale}"
                ),
                evidence_chain=current.evidence_chain,
                validation_plan=current.validation_plan,
                false_positive_notes=current.false_positive_notes,
                risk_adjustment=current.risk_adjustment,
            )
        return current


MultiRoundLLMReviewAgent = MultiAgentLLMReviewAgent


class HeuristicThenLLMReviewAgent:
    name = "heuristic-plus-llm-coordinator"

    def __init__(
        self,
        llm_agent: ReviewAgent,
        heuristic_agent: HeuristicReviewAgent | None = None,
        top_n: int = 20,
    ) -> None:
        self.llm_agent = llm_agent
        self.heuristic_agent = heuristic_agent or HeuristicReviewAgent()
        self.top_n = max(0, top_n)

    def review(self, profile: RepositoryProfile, findings: list[Finding]) -> list[FindingReview]:
        heuristic_reviews = self.heuristic_agent.review(profile, findings)
        if self.top_n <= 0 or not findings:
            return heuristic_reviews

        selected = select_llm_findings(findings, self.top_n)
        llm_reviews = self.llm_agent.review(profile, selected)
        llm_by_id = {review.finding_id: review for review in llm_reviews}
        return [
            llm_by_id.get(review.finding_id, review)
            for review in heuristic_reviews
        ]


def select_llm_findings(findings: list[Finding], top_n: int) -> list[Finding]:
    severity_order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Info": 4}
    scanner_weight = {
        "codeql": 0,
        "joern": 0,
        "multi-scanner": 0,
        "semgrep": 1,
        "rule-based-scanner": 2,
        "bandit": 3,
        "gitleaks": 0,
        "osv": 2,
        "pip-audit": 2,
    }
    ranked = sorted(
        findings,
        key=lambda finding: (
            severity_order.get(finding.severity, 99),
            scanner_weight.get(finding.scanner, 5),
            finding.file_path,
            finding.line,
            finding.title,
        ),
    )
    return ranked[: max(0, top_n)]


def create_review_agent(
    use_llm: bool | None = None,
    profile: str | None = None,
    rounds: int = 1,
    llm_top_n: int = 20,
    budget_ledger: Any = None,
) -> ReviewAgent:
    config = load_role_llm_config("auditor", enabled=use_llm, fallback_profile=profile)
    if config.is_ready:
        critic_config = load_role_llm_config("critic", enabled=use_llm, fallback_profile=profile)
        judge_config = load_role_llm_config("judge", enabled=use_llm, fallback_profile=profile)
        return HeuristicThenLLMReviewAgent(
            MultiAgentLLMReviewAgent(
                config,
                critic_config=critic_config if critic_config.is_ready else config,
                judge_config=judge_config if judge_config.is_ready else config,
                rounds=rounds,
                budget_ledger=budget_ledger,
            ),
            top_n=llm_top_n,
        )
    return HeuristicReviewAgent()


def _review(
    finding: Finding,
    verdict: str,
    confidence: str,
    rationale: str,
    evidence_chain: list[str],
    validation_plan: list[str],
    false_positive_notes: list[str],
    risk_adjustment: str,
) -> FindingReview:
    return FindingReview(
        finding_id=finding.finding_id,
        reviewer=HeuristicReviewAgent.name,
        verdict=verdict,
        confidence=confidence,
        rationale=rationale,
        evidence_chain=evidence_chain,
        validation_plan=validation_plan,
        false_positive_notes=false_positive_notes,
        risk_adjustment=risk_adjustment,
    )


def build_finding_context(profile: RepositoryProfile, finding: Finding, radius: int = 4) -> FindingContext:
    source_path = profile.root / Path(finding.file_path)
    try:
        lines = source_path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return FindingContext(finding=finding, code_context=finding.snippet)

    start = max(finding.line - radius, 1)
    end = min(finding.line + radius, len(lines))
    numbered_lines = [
        f"{line_number}: {lines[line_number - 1]}"
        for line_number in range(start, end + 1)
    ]
    return FindingContext(finding=finding, code_context="\n".join(numbered_lines))


def build_llm_system_prompt() -> str:
    return (
        "你是一个开源项目安全审计与验证智能体。"
        "你的任务是判断扫描器候选结果是否可能是真实漏洞，并给出可复现、非破坏性的验证计划。"
        "不要编造不存在的调用链；证据不足时使用 needs_manual_review。"
        "verdict 字段只能取以下三个值之一：likely_true_positive、false_positive、needs_manual_review。"
        "不要使用 likely_false_positive、unknown、uncertain 等其他值。"
        "confidence 字段只能取以下三个值之一：High、Medium、Low。"
        "输出必须是严格 JSON，不要输出 Markdown 代码块。"
    )


def build_llm_review_prompt(profile: RepositoryProfile, context: FindingContext) -> str:
    finding = context.finding
    contract = {
        "verdict": "likely_true_positive | false_positive | needs_manual_review (仅此三个值，禁止使用 likely_false_positive 或 unknown)",
        "confidence": "High | Medium | Low",
        "rationale": "一句到三句话说明判断依据",
        "evidence_chain": ["证据 1", "证据 2"],
        "validation_plan": ["非破坏性验证步骤 1", "非破坏性验证步骤 2"],
        "false_positive_notes": ["可能误报条件"],
        "risk_adjustment": "严重性调整建议",
    }
    return "\n".join(
        [
            "请复核下面的候选安全缺陷。",
            "",
            f"项目路径: {profile.root}",
            f"语言分布: {profile.languages}",
            f"识别框架: {profile.frameworks}",
            f"入口点数量: {len(profile.entry_points)}",
            "",
            f"漏洞类型: {finding.category}",
            f"严重等级: {finding.severity}",
            f"位置: {finding.file_path}:{finding.line}",
            f"扫描器: {finding.scanner}",
            f"标题: {finding.title}",
            f"扫描证据: {finding.evidence}",
            f"原始建议: {finding.recommendation}",
            "",
            "代码上下文:",
            "```",
            context.code_context,
            "```",
            "",
            "请只输出 JSON，字段格式如下:",
            json.dumps(contract, ensure_ascii=False, indent=2),
        ]
    )


def build_llm_critique_prompt(
    profile: RepositoryProfile,
    context: FindingContext,
    first_review: FindingReview,
) -> str:
    return "\n".join(
        [
            "你正在进行第二轮安全审计复核。请专门质疑第一轮结论，寻找证据缺口、不可达路径、已有防护和误报条件。",
            "仍然只能输出同样结构的严格 JSON。",
            "",
            f"项目: {profile.root}",
            f"运行时画像: {profile.runtime}",
            f"入口数量: {len(profile.entry_points)}",
            f"数据流线索: {profile.data_flows[:8]}",
            "",
            "第一轮结论:",
            json.dumps(first_review.to_dict(), ensure_ascii=False, indent=2),
            "",
            "代码上下文:",
            "```",
            context.code_context,
            "```",
        ]
    )


def build_llm_final_prompt(
    profile: RepositoryProfile,
    context: FindingContext,
    first_review: FindingReview,
    critique: FindingReview,
) -> str:
    return "\n".join(
        [
            "你正在进行最终裁决。请综合第一轮判断和第二轮质疑，给出最终漏洞真实性、置信度、证据链和真实服务验证计划。",
            "如果缺少 source-to-sink 可达证据，必须输出 needs_manual_review，不能臆造调用链。只输出严格 JSON。",
            "",
            f"项目: {profile.root}",
            f"运行时画像: {profile.runtime}",
            f"入口点样本: {profile.entry_points[:12]}",
            f"数据流样本: {profile.data_flows[:12]}",
            "",
            "第一轮判断:",
            json.dumps(first_review.to_dict(), ensure_ascii=False, indent=2),
            "",
            "第二轮质疑:",
            json.dumps(critique.to_dict(), ensure_ascii=False, indent=2),
            "",
            "代码上下文:",
            "```",
            context.code_context,
            "```",
        ]
    )


VERDICT_ALIASES: dict[str, str] = {
    "likely_false_positive": "false_positive",
    "likely_fp": "false_positive",
    "false_positive": "false_positive",
    "fp": "false_positive",
    "likely_true_positive": "likely_true_positive",
    "likely_tp": "likely_true_positive",
    "true_positive": "likely_true_positive",
    "tp": "likely_true_positive",
    "needs_manual_review": "needs_manual_review",
    "unknown": "needs_manual_review",
    "uncertain": "needs_manual_review",
    "inconclusive": "needs_manual_review",
    "needs_review": "needs_manual_review",
}

VALID_VERDICTS = {"likely_true_positive", "false_positive", "needs_manual_review"}

CONFIDENCE_ALIASES: dict[str, str] = {
    "high": "High",
    "medium": "Medium",
    "low": "Low",
    "very high": "High",
    "very low": "Low",
}


def normalize_verdict(raw: str) -> str:
    """Normalize a raw verdict string to one of the three canonical values."""
    key = raw.strip().lower()
    return VERDICT_ALIASES.get(key, "needs_manual_review")


def parse_llm_review(finding: Finding, content: str, reviewer: str) -> FindingReview:
    data = _load_json_object(content)
    raw_verdict = _as_string(data, "verdict")
    verdict = normalize_verdict(raw_verdict)
    raw_confidence = _as_string(data, "confidence")
    confidence = CONFIDENCE_ALIASES.get(raw_confidence.strip().lower(), raw_confidence.strip())
    if confidence not in {"High", "Medium", "Low"}:
        confidence = "Medium"
    return FindingReview(
        finding_id=finding.finding_id,
        reviewer=reviewer,
        verdict=verdict,
        confidence=confidence,
        rationale=_as_string(data, "rationale"),
        evidence_chain=_as_string_list(data, "evidence_chain"),
        validation_plan=_as_string_list(data, "validation_plan"),
        false_positive_notes=_as_string_list(
            data,
            "false_positive_notes",
            default=["暂未发现明显误报条件。"],
        ),
        risk_adjustment=_as_string(
            data,
            "risk_adjustment",
            default="No severity adjustment proposed.",
        ),
    )


def _load_json_object(content: str) -> dict[str, object]:
    text = content.strip()
    if text.startswith("```"):
        text = text.strip("`").strip()
        if text.startswith("json"):
            text = text[4:].strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start < 0 or end <= start:
            raise
        data = json.loads(text[start : end + 1])
    if not isinstance(data, dict):
        raise ValueError("LLM JSON output must be an object.")
    return data


def _as_string(
    data: dict[str, object],
    key: str,
    default: str | None = None,
) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        if default is not None:
            return default
        raise ValueError(f"LLM JSON field `{key}` must be a non-empty string.")
    return value.strip()


def _as_string_list(data: dict[str, object], key: str, default: list[str] | None = None) -> list[str]:
    value = data.get(key)
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    if not isinstance(value, list):
        if default is not None:
            return default
        return []
    strings = [item.strip() for item in value if isinstance(item, str) and item.strip()]
    if not strings:
        if default is not None:
            return default
        return []
    return strings
