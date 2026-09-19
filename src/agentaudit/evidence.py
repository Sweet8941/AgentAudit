from __future__ import annotations

from dataclasses import replace
from typing import Any

from .models import (
    COST_RANK,
    EvidenceGraph,
    EvidenceLedgerEntry,
    EvidenceNode,
    Finding,
    FindingReview,
    RepositoryProfile,
    ValidationResult,
    VerificationAction,
)


COMMON_OBLIGATIONS = [
    ("location", "定位到具体文件与代码行"),
    ("risky_sink", "存在危险 Sink 或安全敏感操作"),
    ("controllable_source", "存在外部可控输入或敏感数据来源"),
    ("propagation", "Source 到 Sink 的传播路径可解释"),
    ("missing_guard", "缺少参数化、过滤、鉴权或边界校验"),
    ("verification", "具备可复现验证或安全复核结果"),
]

TYPE_OBLIGATIONS = {
    "Secret Exposure": [
        ("location", "定位到具体文件与代码行"),
        ("secret_shape", "值形态符合密钥、Token、密码或私钥特征"),
        ("not_placeholder", "不是明显示例占位符"),
        ("rotation_needed", "需要轮换或迁移到密钥管理"),
        ("verification", "生成本地复核清单"),
    ],
    "Hardcoded Credentials": [
        ("location", "定位到具体文件与代码行"),
        ("credential_shape", "值形态符合密码、密钥、Token 特征"),
        ("not_placeholder", "不是示例或测试占位符"),
        ("no_env_override", "未通过环境变量或配置覆盖机制提供"),
        ("verification", "复核凭据是否有效"),
    ],
    "SQL Injection": COMMON_OBLIGATIONS,
    "Command Injection": COMMON_OBLIGATIONS,
    "Path Traversal": COMMON_OBLIGATIONS,
    "Unsafe Evaluation": COMMON_OBLIGATIONS,
    "Remote Code Execution": COMMON_OBLIGATIONS,
    "SSRF": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在 HTTP 请求或 URL 获取操作"),
        ("controllable_source", "URL 来源可由外部输入控制"),
        ("propagation", "Source 到 Sink 传播路径可解释"),
        ("missing_guard", "缺少 URL 白名单或内网地址过滤"),
        ("verification", "验证 SSRF 是否可触发"),
    ],
    "XSS": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在 HTML 输出或 DOM 操作"),
        ("controllable_source", "输出内容来自外部输入"),
        ("propagation", "Source 到 Sink 传播路径可解释"),
        ("missing_guard", "缺少输出编码或 CSP 防护"),
        ("verification", "验证 XSS 是否可触发"),
    ],
    "Insecure Deserialization": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在反序列化函数调用"),
        ("controllable_source", "反序列化数据来源可被外部控制"),
        ("propagation", "Source 到 Sink 传播路径可解释"),
        ("missing_guard", "缺少类型校验或沙箱隔离"),
        ("verification", "验证反序列化是否可利用"),
    ],
    "Dependency Vulnerability": [
        ("manifest", "定位到依赖清单或锁文件"),
        ("affected_package", "识别受影响组件和版本"),
        ("advisory", "存在公开漏洞公告或工具证据"),
        ("runtime_relevance", "确认运行环境是否加载该依赖"),
        ("verification", "生成升级与复扫计划"),
    ],
    "CSRF": [
        ("location", "定位到具体文件与代码行"),
        ("state_changing", "操作改变服务器状态"),
        ("no_csrf_token", "缺少 CSRF Token 校验"),
        ("controllable_source", "请求可由跨域页面发起"),
        ("verification", "验证 CSRF 是否可触发"),
    ],
    "Open Redirect": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在重定向函数调用"),
        ("controllable_source", "重定向目标来自外部输入"),
        ("missing_guard", "缺少目标白名单校验"),
        ("verification", "验证重定向是否可利用"),
    ],
    "XXE": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在 XML 解析函数调用"),
        ("controllable_source", "XML 内容来自外部输入"),
        ("missing_guard", "未禁用外部实体处理"),
        ("verification", "验证 XXE 是否可触发"),
    ],
    "LDAP Injection": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在 LDAP 查询函数调用"),
        ("controllable_source", "查询参数来自外部输入"),
        ("missing_guard", "缺少参数化查询或输入过滤"),
        ("verification", "验证 LDAP 注入是否可利用"),
    ],
    "SSTI": [
        ("location", "定位到具体文件与代码行"),
        ("risky_sink", "存在模板渲染函数调用"),
        ("controllable_source", "模板内容来自外部输入"),
        ("missing_guard", "缺少沙箱隔离或表达式限制"),
        ("verification", "验证模板注入是否可利用"),
    ],
    "Permission Bypass": [
        ("location", "定位到具体文件与代码行"),
        ("missing_auth_check", "接口缺少鉴权校验"),
        ("sensitive_operation", "操作涉及敏感数据或权限"),
        ("alternative_path", "存在绕过鉴权的替代路径"),
        ("verification", "验证权限绕过是否可利用"),
    ],
    "Authentication Bypass": [
        ("location", "定位到具体文件与代码行"),
        ("auth_logic_flaw", "认证逻辑存在缺陷"),
        ("sensitive_operation", "操作需要已认证身份"),
        ("bypass_path", "存在绕过认证的路径或方法"),
        ("verification", "验证认证绕过是否可利用"),
    ],
    "Sensitive Information Exposure": [
        ("location", "定位到具体文件与代码行"),
        ("sensitive_data", "涉及敏感数据"),
        ("exposure_path", "数据通过日志、错误信息或配置暴露"),
        ("missing_protection", "缺少脱敏或访问控制"),
        ("verification", "验证信息泄露是否可利用"),
    ],
    "Dangerous Configuration": [
        ("location", "定位到具体文件与代码行"),
        ("config_item", "配置项影响安全行为"),
        ("insecure_value", "配置值不安全（如 Debug=True、CORS=*）"),
        ("production_impact", "影响生产环境安全"),
        ("verification", "验证危险配置的影响"),
    ],
    "Weak Cryptography": [
        ("location", "定位到具体文件与代码行"),
        ("crypto_usage", "存在加密算法调用"),
        ("algorithm_weakness", "使用了不安全算法（MD5/DES/ECB等）"),
        ("security_impact", "影响数据机密性或完整性"),
        ("verification", "验证弱加密是否可利用"),
    ],
    "Insecure Random": [
        ("location", "定位到具体文件与代码行"),
        ("random_usage", "存在随机数生成调用"),
        ("security_context", "随机数用于安全场景（Token/密钥等）"),
        ("weak_generator", "使用了不安全随机数生成器"),
        ("verification", "验证弱随机数是否可利用"),
    ],
    "JWT Misconfiguration": [
        ("location", "定位到具体文件与代码行"),
        ("jwt_usage", "存在 JWT 相关操作"),
        ("algorithm_weakness", "使用了弱算法或 none 算法"),
        ("validation_gap", "缺少过期校验或签名验证"),
        ("verification", "验证 JWT 配置错误是否可利用"),
    ],
    "Arbitrary File Upload": [
        ("location", "定位到具体文件与代码行"),
        ("upload_endpoint", "存在文件上传接口"),
        ("no_type_check", "缺少文件类型校验"),
        ("executable_upload", "可上传可执行文件"),
        ("verification", "验证文件上传是否可利用"),
    ],
    "Arbitrary File Read": [
        ("location", "定位到具体文件与代码行"),
        ("file_access", "存在文件读取操作"),
        ("controllable_source", "读取路径来自外部输入"),
        ("missing_guard", "缺少路径规范化或权限校验"),
        ("verification", "验证任意文件读取是否可利用"),
    ],
    "Buffer Overflow": [
        ("location", "定位到具体文件与代码行"),
        ("unsafe_api", "使用了不安全内存操作函数"),
        ("controllable_size", "缓冲区大小可由外部输入影响"),
        ("missing_bound_check", "缺少边界检查"),
        ("verification", "验证缓冲区溢出是否可利用"),
    ],
    "Use After Free": [
        ("location", "定位到具体文件与代码行"),
        ("free_operation", "存在内存释放操作"),
        ("use_after_free_path", "释放后存在使用路径"),
        ("controllable_timing", "释放和使用的时序可受影响"),
        ("verification", "验证 UAF 是否可利用"),
    ],
    "Integer Overflow": [
        ("location", "定位到具体文件与代码行"),
        ("arithmetic_operation", "存在整型运算操作"),
        ("overflow_possible", "运算结果可能溢出"),
        ("security_impact", "溢出导致安全相关逻辑错误"),
        ("verification", "验证整数溢出是否可利用"),
    ],
    "Weak Password": [
        ("location", "定位到具体文件与代码行"),
        ("default_or_weak", "存在默认密码或弱认证逻辑"),
        ("authentication_impact", "影响系统认证安全"),
        ("no_force_change", "未强制修改默认密码"),
        ("verification", "验证弱密码是否可利用"),
    ],
}


class EvidenceObligationGenerator:
    name = "evidence-obligation-generator"

    def build_graph(
        self,
        profile: RepositoryProfile,
        finding: Finding,
        review: FindingReview | None = None,
        validation: ValidationResult | None = None,
        supplemental_entries: list[EvidenceLedgerEntry] | None = None,
    ) -> tuple[EvidenceGraph, list[EvidenceLedgerEntry]]:
        nodes = [
            EvidenceNode(node_id=node_id, label=label)
            for node_id, label in _obligations_for(finding.category)
        ]
        ledger = _collect_ledger(profile, finding, review, validation)
        if supplemental_entries:
            ledger.extend(supplemental_entries)
        node_map = {node.node_id: node for node in nodes}
        for entry in ledger:
            if entry.node_id in node_map:
                node_map[entry.node_id] = replace(
                    node_map[entry.node_id],
                    status=entry.status,
                    source=entry.producer,
                    detail=entry.evidence,
                )
        nodes = list(node_map.values())
        supported = sum(1 for node in nodes if node.status == "Supported")
        refuted = any(node.status == "Refuted" for node in nodes)
        coverage = supported / len(nodes) if nodes else 0.0
        missing = [node.label for node in nodes if node.status == "Unknown"]
        decision = _decision_from_evidence(finding, review, validation, coverage, refuted)
        edges = [(nodes[index].node_id, nodes[index + 1].node_id) for index in range(len(nodes) - 1)]
        return (
            EvidenceGraph(
                finding_id=finding.finding_id,
                vulnerability_type=finding.category,
                nodes=nodes,
                edges=edges,
                decision=decision,
                coverage=round(coverage, 2),
                missing_nodes=missing,
            ),
            ledger,
        )


class CostAwareScheduler:
    name = "cost-aware-scheduler"

    def next_actions(self, graph: EvidenceGraph, finding: Finding) -> list[str]:
        unknown = {node.node_id for node in graph.nodes if node.status == "Unknown"}
        actions: list[str] = []
        if "controllable_source" in unknown or "propagation" in unknown:
            actions.append("构建轻量调用图，追踪 Source 到 Sink 的函数级路径。")
        if "missing_guard" in unknown:
            actions.append("执行 AST/规则复核，检查过滤、参数化、鉴权或路径边界约束。")
        if "runtime_relevance" in unknown:
            actions.append("确认部署依赖是否包含受影响版本，并记录补偿控制。")
        if finding.severity in {"Critical", "High"} and graph.coverage < 0.75:
            actions.append("对高危且证据不足的候选启用多轮 LLM/工具交叉复核。")
        if "verification" in unknown:
            actions.append("生成非破坏性本地 PoC 或人工复核模板。")
        return actions or ["证据已基本闭合，可进入报告生成或人工裁决。"]

    def select_action(
        self,
        graph: EvidenceGraph,
        finding: Finding,
        done_actions: set[str],
        llm_available: bool = False,
        is_top_n: bool = False,
        runtime_available: bool = False,
        budget_remaining: int = 0,
        rag_available: bool = False,
    ) -> VerificationAction | None:
        unknown = {node.node_id for node in graph.nodes if node.status == "Unknown"}
        if not unknown:
            return None

        candidates: list[VerificationAction] = []

        needs_propagation = "propagation" in unknown or "missing_guard" in unknown
        needs_source = "controllable_source" in unknown
        needs_verification = "verification" in unknown

        if needs_source and "ast_analysis" not in done_actions:
            candidates.append(VerificationAction(
                action_type="ast_analysis",
                target_node="controllable_source",
                estimated_cost="low",
                description="AST 数据流分析追踪 Source 到 Sink 路径",
                priority=0.6,
            ))

        if needs_propagation:
            if "heuristic_review" not in done_actions:
                candidates.append(VerificationAction(
                    action_type="heuristic_review",
                    target_node="propagation",
                    estimated_cost="low",
                    description="启发式复核快速判断传播路径和防护缺失",
                    priority=0.5,
                ))
            if rag_available and "rag_lookup" not in done_actions:
                candidates.append(VerificationAction(
                    action_type="rag_lookup",
                    target_node="missing_guard" if "missing_guard" in unknown else "propagation",
                    estimated_cost="low",
                    description="RAG 检索 CWE 缓解模式和 OWASP 防护指南",
                    priority=0.55,
                ))
            if llm_available and is_top_n and "llm_review" not in done_actions:
                if finding.severity in {"Critical", "High"} and budget_remaining >= 2:
                    candidates.append(VerificationAction(
                        action_type="llm_multi_round",
                        target_node="propagation",
                        estimated_cost="high",
                        description="三轮 LLM 复核(auditor→critic→judge)验证传播路径",
                        priority=0.9,
                    ))
                else:
                    candidates.append(VerificationAction(
                        action_type="llm_review",
                        target_node="propagation",
                        estimated_cost="medium",
                        description="单轮 LLM 复核验证传播路径",
                        priority=0.7,
                    ))

        if needs_verification:
            if "safe_validation" not in done_actions:
                candidates.append(VerificationAction(
                    action_type="safe_validation",
                    target_node="verification",
                    estimated_cost="low",
                    description="生成安全验证工件",
                    priority=0.4,
                ))
            if (
                runtime_available
                and finding.severity in {"Critical", "High"}
                and "docker_probe" not in done_actions
                and budget_remaining >= 1
            ):
                candidates.append(VerificationAction(
                    action_type="docker_probe",
                    target_node="verification",
                    estimated_cost="high",
                    description="Docker 沙箱 HTTP 探测验证",
                    priority=0.3,
                ))
            if (
                runtime_available
                and finding.category in {"SQL Injection", "Command Injection", "Path Traversal"}
                and "exploit_execute" not in done_actions
                and budget_remaining >= 1
            ):
                candidates.append(VerificationAction(
                    action_type="exploit_execute",
                    target_node="verification",
                    estimated_cost="high",
                    description="自动化漏洞利用执行与 Oracle 判定",
                    priority=0.85,
                ))

        candidates = [c for c in candidates if c.action_type not in done_actions]
        if not candidates:
            return None

        candidates.sort(key=lambda a: (-a.priority, COST_RANK.get(a.estimated_cost, 1)))
        return candidates[0]


def should_trigger_search(finding: Finding, graph: EvidenceGraph) -> bool:
    if finding.severity not in {"Critical", "High"}:
        return False
    if graph.coverage >= 0.75:
        return False
    has_supported = any(n.status == "Supported" for n in graph.nodes)
    has_refuted = any(n.status == "Refuted" for n in graph.nodes)
    has_conflict = has_supported and has_refuted
    low_coverage = graph.coverage < 0.5
    return has_conflict or low_coverage


def _obligations_for(category: str) -> list[tuple[str, str]]:
    if category in TYPE_OBLIGATIONS:
        return TYPE_OBLIGATIONS[category]
    lowered = category.lower()
    for key, obligations in TYPE_OBLIGATIONS.items():
        if key.lower() in lowered:
            return obligations
    return COMMON_OBLIGATIONS


def _collect_ledger(
    profile: RepositoryProfile,
    finding: Finding,
    review: FindingReview | None,
    validation: ValidationResult | None,
) -> list[EvidenceLedgerEntry]:
    entries = [
        EvidenceLedgerEntry(
            finding_id=finding.finding_id,
            node_id="location",
            status="Supported",
            producer=finding.scanner,
            evidence=f"{finding.file_path}:{finding.line}",
            cost="low",
        ),
        EvidenceLedgerEntry(
            finding_id=finding.finding_id,
            node_id=_sink_node_for(finding.category),
            status="Supported",
            producer=finding.scanner,
            evidence=finding.evidence,
            cost="low",
        ),
    ]
    entries.extend(_tool_data_flow_entries(finding))
    entries.extend(_data_flow_entries(profile, finding))
    if _has_entry_point_near(profile, finding):
        entries.append(
            EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id="controllable_source",
                status="Supported",
                producer="recon-agent",
                evidence="仓库解析发现同文件内存在 Web/CLI/请求入口点。",
                cost="low",
            )
        )
    if review:
        review_status = "Refuted" if review.verdict == "false_positive" else "Supported"
        entries.append(
            EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id="propagation",
                status=review_status if review.verdict != "needs_manual_review" else "Unknown",
                producer=review.reviewer,
                evidence=review.rationale,
                cost="medium",
            )
        )
        entries.append(
            EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id="missing_guard",
                status=review_status if review.verdict != "needs_manual_review" else "Unknown",
                producer=review.reviewer,
                evidence="复核智能体给出误报条件和风险调整建议。",
                cost="medium",
            )
        )
    if validation:
        entries.append(
            EvidenceLedgerEntry(
                finding_id=finding.finding_id,
                node_id="verification",
                status="Supported" if validation.status == "verified" else "Unknown",
                producer=validation.validator,
                evidence=validation.summary,
                cost="high" if "docker" in validation.validation_type else "medium",
            )
        )
    if finding.category == "Dependency Vulnerability":
        entries.extend(_dependency_entries(finding))
    if finding.category == "Secret Exposure":
        entries.extend(_secret_entries(finding))
    return entries


def _tool_data_flow_entries(finding: Finding) -> list[EvidenceLedgerEntry]:
    code_flow = finding.metadata.get("code_flow")
    if not isinstance(code_flow, list) or len(code_flow) < 2:
        return []
    start = code_flow[0]
    end = code_flow[-1]
    start_path = str(start.get("path", "unknown")) if isinstance(start, dict) else "unknown"
    end_path = str(end.get("path", "unknown")) if isinstance(end, dict) else "unknown"
    start_line = str(start.get("line", "?")) if isinstance(start, dict) else "?"
    end_line = str(end.get("line", "?")) if isinstance(end, dict) else "?"
    entries = [
        EvidenceLedgerEntry(
            finding_id=finding.finding_id,
            node_id="controllable_source",
            status="Supported",
            producer=f"{finding.scanner}-dataflow",
            evidence=f"Tool trace source at {start_path}:{start_line}.",
            cost="low",
        ),
        EvidenceLedgerEntry(
            finding_id=finding.finding_id,
            node_id="propagation",
            status="Supported",
            producer=f"{finding.scanner}-dataflow",
            evidence=f"Tool trace contains {len(code_flow)} locations from {start_path}:{start_line} to {end_path}:{end_line}.",
            cost="low",
        ),
    ]
    if len(code_flow) > 2:
        intermediate = code_flow[1:-1]
        path_summary = " -> ".join(
            f"{loc.get('path', '?')}:{loc.get('line', '?')}" if isinstance(loc, dict) else "?"
            for loc in intermediate[:5]
        )
        entries.append(EvidenceLedgerEntry(
            finding_id=finding.finding_id,
            node_id="propagation",
            status="Supported",
            producer=f"{finding.scanner}-dataflow-detail",
            evidence=f"Intermediate flow: {path_summary}",
            cost="low",
        ))
    return entries


def _data_flow_entries(profile: RepositoryProfile, finding: Finding) -> list[EvidenceLedgerEntry]:
    entries: list[EvidenceLedgerEntry] = []
    for flow in _matching_flows(profile.data_flows, finding):
        if flow.get("sources"):
            entries.append(
                EvidenceLedgerEntry(
                    finding_id=finding.finding_id,
                    node_id="controllable_source",
                    status="Supported",
                    producer="data-flow-agent",
                    evidence=_source_summary(flow),
                    cost="low",
                )
            )
        if flow.get("type") in {
            "source_to_sink",
            "cross_function_source_to_sink",
            "cross_file_source_to_sink",
        }:
            entries.append(
                EvidenceLedgerEntry(
                    finding_id=finding.finding_id,
                    node_id="propagation",
                    status="Supported",
                    producer="data-flow-agent",
                    evidence=str(flow.get("summary", "")),
                    cost="low",
                )
            )
    return entries


def _matching_flows(flows: list[dict[str, Any]], finding: Finding) -> list[dict[str, Any]]:
    finding_sink = _expected_sink_type(finding.category)
    matches: list[dict[str, Any]] = []
    for flow in flows:
        if flow.get("file") != finding.file_path:
            continue
        sink_line = int(flow.get("sink_line", -1)) if str(flow.get("sink_line", "")).lstrip("-").isdigit() else -1
        same_area = sink_line < 0 or abs(sink_line - finding.line) <= 4
        if finding_sink and flow.get("sink_type") != finding_sink:
            continue
        if same_area:
            matches.append(flow)
    return matches[:3]


def _source_summary(flow: dict[str, Any]) -> str:
    sources = flow.get("sources") or []
    if not sources:
        return str(flow.get("summary", "发现潜在输入源。"))
    names = ", ".join(f"{item.get('name')}({item.get('source')})" for item in sources)
    return f"静态数据流发现输入源进入危险操作：{names}。"


def _dependency_entries(finding: Finding) -> list[EvidenceLedgerEntry]:
    return [
        EvidenceLedgerEntry(finding.finding_id, "manifest", "Supported", finding.scanner, finding.file_path, "low"),
        EvidenceLedgerEntry(finding.finding_id, "affected_package", "Supported", finding.scanner, finding.snippet, "low"),
        EvidenceLedgerEntry(finding.finding_id, "advisory", "Supported", finding.scanner, finding.evidence, "low"),
    ]


def _secret_entries(finding: Finding) -> list[EvidenceLedgerEntry]:
    return [
        EvidenceLedgerEntry(
            finding.finding_id,
            "secret_shape",
            "Supported",
            finding.scanner,
            "命中密钥形态或敏感变量名规则。",
            "low",
        ),
        EvidenceLedgerEntry(
            finding.finding_id,
            "rotation_needed",
            "Supported",
            "knowledge-base-agent",
            "密钥泄露修复模板要求轮换凭据并迁移到安全存储。",
            "low",
        ),
    ]


def _sink_node_for(category: str) -> str:
    if category in {"Secret Exposure", "Hardcoded Credentials"}:
        return "secret_shape" if category == "Secret Exposure" else "credential_shape"
    if category == "Dependency Vulnerability":
        return "advisory"
    if category == "SSRF":
        return "risky_sink"
    if category == "XSS":
        return "risky_sink"
    if category == "Insecure Deserialization":
        return "risky_sink"
    if category == "CSRF":
        return "no_csrf_token"
    if category == "Open Redirect":
        return "risky_sink"
    if category == "XXE":
        return "risky_sink"
    if category == "LDAP Injection":
        return "risky_sink"
    if category == "SSTI":
        return "risky_sink"
    if category == "Permission Bypass":
        return "missing_auth_check"
    if category == "Authentication Bypass":
        return "auth_logic_flaw"
    if category == "Sensitive Information Exposure":
        return "sensitive_data"
    if category == "Dangerous Configuration":
        return "insecure_value"
    if category == "Weak Cryptography":
        return "algorithm_weakness"
    if category == "Insecure Random":
        return "weak_generator"
    if category == "JWT Misconfiguration":
        return "algorithm_weakness"
    if category == "Arbitrary File Upload":
        return "upload_endpoint"
    if category == "Arbitrary File Read":
        return "file_access"
    if category == "Buffer Overflow":
        return "unsafe_api"
    if category == "Use After Free":
        return "free_operation"
    if category == "Integer Overflow":
        return "arithmetic_operation"
    if category == "Weak Password":
        return "default_or_weak"
    return "risky_sink"


def _expected_sink_type(category: str) -> str | None:
    lowered = category.lower()
    if "sql" in lowered:
        return "sql_execution"
    if "command" in lowered:
        return "command_execution"
    if "path" in lowered:
        return "file_access"
    if "unsafe evaluation" in lowered:
        return "unsafe_evaluation"
    return None


def _has_entry_point_near(profile: RepositoryProfile, finding: Finding) -> bool:
    for entry in profile.entry_points:
        if str(entry.get("file")) != finding.file_path:
            continue
        entry_line = entry.get("line")
        if entry_line is None:
            return True
        try:
            distance = abs(int(entry_line) - finding.line)
        except (TypeError, ValueError):
            return True
        if distance <= 5:
            return True
    return False


def _has_strong_verification(validation: ValidationResult | None, finding: Finding) -> bool:
    """Determine whether the validation constitutes strong (exploit-level) verification.

    P0 hardening: HTTP reachability alone is NOT strong verification.
    Only an exploit oracle that successfully triggered the vulnerability counts.

    Strong verification requires ALL of:
      - validation.status == "verified"
      - validation_type indicates a real exploit (contains "exploit")
      - at least one artifact was produced (PoC script, result JSON, etc.)

    Status semantics:
      - prepared:  PoC generated but not executed
      - attempted:  executed but assertion failed
      - reachable:  service/entry is reachable (HTTP probe only)
      - verified:   vulnerability success criterion met (exploit oracle passed)
      - failed:     environment or execution failure
    """
    if validation is None:
        return False
    if validation.status != "verified":
        return False
    if "exploit" not in validation.validation_type.lower():
        return False
    if not validation.artifacts:
        return False
    return True


def _decision_from_evidence(
    finding: Finding,
    review: FindingReview | None,
    validation: ValidationResult | None,
    coverage: float,
    refuted: bool,
) -> str:
    """Map evidence state to a verdict string.

    Verdict hierarchy (most to least confident):
      - Rejected:   at least one evidence node is Refuted
      - Verified:   exploit oracle passed (requires status="verified" + exploit type + artifacts)
      - Likely:     strong review + good evidence coverage, but no exploit proof
      - Needs Review:      some evidence but not enough for Likely
      - Needs Verification: high severity but low evidence
      - Candidate:  low severity, low evidence

    HTTP reachability alone can NEVER produce Verified.
    """
    if refuted:
        return "Rejected"
    if _has_strong_verification(validation, finding):
        return "Verified"

    has_code_flow = bool(finding.metadata.get("code_flow")) and len(finding.metadata.get("code_flow", [])) >= 2
    has_tool_data_flow = finding.scanner in ("codeql", "joern", "codeql-dataflow", "joern-dataflow") and has_code_flow

    if review and review.verdict == "likely_true_positive":
        if has_tool_data_flow and coverage >= 0.6:
            return "Likely"
        if has_tool_data_flow and coverage >= 0.4:
            return "Likely"
        if coverage >= 0.6:
            return "Likely"
        return "Needs Review"

    if has_tool_data_flow and coverage >= 0.6:
        return "Likely"

    if review and review.verdict not in ("false_positive",):
        if coverage >= 0.75:
            return "Likely"
        if coverage >= 0.5:
            return "Needs Review"

    if coverage >= 0.5:
        return "Needs Review"

    if finding.severity in {"Critical", "High"}:
        return "Needs Verification"

    return "Candidate"
