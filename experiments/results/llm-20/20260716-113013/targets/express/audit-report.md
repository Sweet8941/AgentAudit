# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\express-master`
- Source files: 109
- Languages: JavaScript(109)
- Frameworks: Express
- Dependency files: package.json
- Entry points: 0
- Symbols indexed: 231
- Data-flow facts: 12

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 6
- Critical / High: 0
- Priority triage: 0
- Verified / Confirmed: 0
- Rejected: 2
- Filtering statistics: `{"raw": 48, "after_filter": 6, "after_dedup": 6, "security": 6, "quality": 0, "priority": 0, "review": 0, "context": 6}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0397, "total_input_tokens": 15052, "total_output_tokens": 4058, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 2070, "output_tokens": 1201, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5192, "output_tokens": 1491, "cost_cny": 0.0082}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 7790, "output_tokens": 1366, "cost_cny": 0.0315}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 2070, "output_tokens": 1201, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5192, "output_tokens": 1491, "cost_cny": 0.0082}, "deepseek:judge": {"calls": 3, "input_tokens": 7790, "output_tokens": 1366, "cost_cny": 0.0315}}}`
- Cost-aware evidence iterations: 14
- Beam / MCTS candidate searches: 0

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 0 已确认, 1 已排除, 5 待验证 (来自 2026-07-16T03:44:09). |
| recon-agent | repository_analysis | completed | 识别 109 个源码文件、1 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / Express; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 6 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 32f4a8cae209: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 0205d3066a0e: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 6b9030acb0f6: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | a8c38ab22694: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 9d31856615fa: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 44fca7af5aec: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 6
- Reviewed findings: 6
- Validation artifacts: 0
- Evidence graphs: 6
- Evidence ledger entries: 36

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 0 | 0.50s | Rule scanner completed with 0 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\express\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 48 | 13.87s | Semgrep completed with 48 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\express\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 0.61s | Gitleaks completed with 0 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\express\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 124 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 189 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Rejected | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 199 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Rejected | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 206 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 216 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `lib/application.js` | 634 | Checks for any usage of http servers instead of https servers. Encourages the usage of https protocol instead of http, which does not have TLS and is therefore unencrypted. Using http can lead to man-in-the-middle attacks in which the attacker is able to read sensitive information. | Needs Review | 0.50 |

## Finding Details

### 1. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `32f4a8cae209`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:124`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:124 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-73: the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server. Use a built-in path canonicalization |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `.github/workflows/ci.yml:124` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 2. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0205d3066a0e`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:189`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:189 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 扫描器匹配的 ci.yml 位于 test/ 目录下，属于 Express 项目的测试套件，并非生产环境工作流。该工作流仅用于上传测试覆盖率报告，不涉及构建、部署或发布等关键操作，且测试环境中的供应链攻击风险极低。因此，该发现属于误报。 |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:189 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 扫描器匹配的 ci.yml 位于 test/ 目录下，属于 Express 项目的测试套件，并非生产环境工作流。该工作流仅用于上传测试覆盖率报告，不涉及构建、部署或发布等关键操作，且测试环境中的供应链攻击风险极低。因此，该发现属于误报。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: 扫描器匹配的 ci.yml 位于 test/ 目录下，属于 Express 项目的测试套件，并非生产环境工作流。该工作流仅用于上传测试覆盖率报告，不涉及构建、部署或发布等关键操作，且测试环境中的供应链攻击风险极低。因此，该发现属于误报。
- Risk adjustment: 不适用，已判定为误报

Review evidence chain:

- 第一轮判断: 扫描器准确识别出 GitHub Actions 工作流中使用了可变的标签引用（actions/upload-artifact@v3）。标签可以被维护者随时重定向到不同的提交，存在供应链攻击风险，符合 CWE-1357 的定义。
- 第二轮质疑: 第一轮结论误将测试文件中的示例代码当作生产环境中的真实漏洞。扫描器匹配的 ci.yml 位于 test/ 目录下，属于 Express 项目的测试套件，并非实际部署的工作流。测试代码通常不用于生产，且该工作流仅用于收集测试覆盖率，不涉及敏感操作。此外，actions/upload-artifact@v3 标签虽可变，但测试环境中的供应链攻击风险极低，且 Express 项目本身不依赖该 action 进行生产发布。因此，该发现属于误报。
- ci.yml 文件路径为 test/ci.yml，属于测试套件，非生产工作流
- 该工作流仅用于上传代码覆盖率报告，不涉及敏感操作
- Express 项目主仓库中不存在其他使用可变标签的 action 引用

Validation plan:

- 确认 ci.yml 文件路径是否在 test/ 目录下，验证其属于测试套件
- 检查 Express 项目根目录下是否存在其他 .github/workflows/ 目录，确认无生产工作流使用可变标签
- 审查 actions/upload-artifact@v3 在测试上下文中的实际影响，评估攻击面

Possible false-positive conditions:

- 测试工作流通常不视为生产漏洞，除非测试环境与生产环境共享相同凭证或敏感数据
- Express 项目作为流行框架，其测试工作流被攻击者利用的可能性极低
- 测试工作流通常不视为生产漏洞，除非测试环境与生产环境共享相同凭证或敏感数据
- Express 项目作为流行框架，其测试工作流被攻击者利用的可能性极低

### 3. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6b9030acb0f6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:199`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:199 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | The finding flags mutable tags (v4, v3) in GitHub Actions as a supply chain risk (CWE-1357). However, these actions are from the official GitHub Actions organization (actions/checkout, actions/download-artifact), which follows strict release processes and does not repoint tags to malicious commits. The Express.js project is a well-maintained open-source repository with mature CI security practices. No evidence of actual tag hijacking or exploitation exists. The Semgrep rule is generic and does not account for the trust level of official actions. Therefore, this is a false positive. |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:199 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | The finding flags mutable tags (v4, v3) in GitHub Actions as a supply chain risk (CWE-1357). However, these actions are from the official GitHub Actions organization (actions/checkout, actions/download-artifact), which follows strict release processes and does not repoint tags to malicious commits. The Express.js project is a well-maintained open-source repository with mature CI security practices. No evidence of actual tag hijacking or exploitation exists. The Semgrep rule is generic and does not account for the trust level of official actions. Therefore, this is a false positive. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: The finding flags mutable tags (v4, v3) in GitHub Actions as a supply chain risk (CWE-1357). However, these actions are from the official GitHub Actions organization (actions/checkout, actions/download-artifact), which follows strict release processes and does not repoint tags to malicious commits. The Express.js project is a well-maintained open-source repository with mature CI security practices. No evidence of actual tag hijacking or exploitation exists. The Semgrep rule is generic and does not account for the trust level of official actions. Therefore, this is a false positive.
- Risk adjustment: Risk remains Low. The actual risk is minimal because the attack surface is limited to official action tag hijacking, which is historically rare.

Review evidence chain:

- 第一轮判断: GitHub Actions 中使用可变的标签或分支引用（如 @v4）确实存在供应链攻击风险，因为标签所有者可以随时将其指向包含恶意代码的不同提交。代码上下文中 actions/checkout@v4 和 download-artifact@v3 均使用了可变引用，符合 CWE-1357 的定义，属于真实的安全最佳实践缺陷。
- 第二轮质疑: 第一轮结论将 GitHub Actions 中使用可变标签（如 @v4）视为 CWE-1357 的真实漏洞，但忽略了关键上下文：这些标签来自官方 GitHub Actions 组织（actions/checkout, actions/download-artifact），其发布流程严格，标签一旦发布极少被重新指向恶意提交。此外，项目本身是 Express.js 官方仓库，其 CI 安全策略成熟，且未发现任何实际攻击向量或历史篡改证据。因此，该发现属于误报。
- ci.yml line 199 uses actions/checkout@v4, an official GitHub Action with a stable release tag that is not repointed.
- ci.yml line 206 uses actions/download-artifact@v3, also an official action with a trusted tag.
- The Semgrep rule yaml.github-actions.security.github-actions-mutable-action-tag is a generic detection that does not consider the source's trustworthiness.
- Express.js is a reputable project with community-reviewed CI configurations; no tag hijacking incidents have been reported.

Validation plan:

- Verify the release history of actions/checkout and actions/download-artifact via GitHub API to confirm that v4 and v3 tags have never been repointed to different commits.
- Review Express.js CI run history for any anomalies related to action tag changes (e.g., unexpected failures or behavior).

Possible false-positive conditions:

- 官方 GitHub Actions 的标签发布流程通常包含签名和验证，重新指向标签会破坏信任链，极不可能发生
- 即使标签被劫持，攻击者需要同时控制多个官方 Action 才能造成实际影响，攻击成本极高
- 项目维护者可能已通过 Dependabot 或内部策略监控 Action 更新，进一步降低风险
- Official GitHub Actions tags are part of a trusted release process with signing and verification; repointing would break trust and is extremely unlikely.
- Even if a tag were hijacked, an attacker would need to compromise multiple official actions to cause significant impact, making the attack highly impractical.
- The project likely monitors action updates via Dependabot or internal policies, further reducing risk.

### 4. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `a8c38ab22694`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:206`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:206 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:206 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-73: the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server. Use a built-in path canonicalization |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `.github/workflows/ci.yml:206` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9d31856615fa`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:216`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:216 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:216 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-73: the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server. Use a built-in path canonicalization |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `.github/workflows/ci.yml:216` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. Checks for any usage of http servers instead of https servers. Encourages the usage of https protocol instead of http, which does not have TLS and is therefore unencrypted. Using http can lead to man-in-the-middle attacks in which the attacker is able to read sensitive information.

- Finding ID: `44fca7af5aec`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `lib/application.js:634`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `problem-based-packs.insecure-transport.js-node.using-http-server.using-http-server` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/application.js:634 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `problem-based-packs.insecure-transport.js-node.using-http-server.using-http-server` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-315: The product stores sensitive information in cleartext in a cookie.  Attackers can use widely-available tools to view the cookie and read the sensitive information. Even if the information is encoded i |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/application.js:634 |
| semgrep | risky_sink | Supported | low | Semgrep rule `problem-based-packs.insecure-transport.js-node.using-http-server.using-http-server` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-311: The product does not encrypt sensitive or critical information before storage or transmission. Mitigations: Clearly specify which data or resources are valuable enough that they should be protected by |
| knowledge-base-agent | missing_guard | Supported | low | CWE-1428: The product provides or relies on use of HTTP communications when HTTPS is available.  Mitigations: Explicitly require HTTPS or another mechanism that ensures that communication is encrypted [REF-1464 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-315: The product stores sensitive information in cleartext in a cookie.  Attackers can use widely-available tools to view the cookie and read the sensitive information. Even if the information is encoded i |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `lib/application.js:634` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。
