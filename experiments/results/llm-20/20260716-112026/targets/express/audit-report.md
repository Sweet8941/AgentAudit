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
- Rejected: 1
- Filtering statistics: `{"raw": 48, "after_filter": 6, "after_dedup": 6, "security": 6, "quality": 0, "priority": 0, "review": 0, "context": 6}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0399, "total_input_tokens": 14925, "total_output_tokens": 4056, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 2070, "output_tokens": 1190, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5175, "output_tokens": 1398, "cost_cny": 0.008}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 7680, "output_tokens": 1468, "cost_cny": 0.0319}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 2070, "output_tokens": 1190, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5175, "output_tokens": 1398, "cost_cny": 0.008}, "deepseek:judge": {"calls": 3, "input_tokens": 7680, "output_tokens": 1468, "cost_cny": 0.0319}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 0

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 0 已确认, 0 已排除, 2 待验证 (来自 2026-07-15T16:49:36). |
| recon-agent | repository_analysis | completed | 识别 109 个源码文件、1 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / Express; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 6 个候选风险。 |
| llm-auditor-agent | llm_review | completed | target=propagation; cost=medium; review=false_positive/High |
| evidence-planner | iterative_verification | completed | 32f4a8cae209: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-agent | llm_review | completed | target=propagation; cost=medium; review=needs_manual_review/Low |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| evidence-planner | iterative_verification | completed | 0205d3066a0e: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| llm-auditor-agent | llm_review | completed | target=propagation; cost=medium; review=needs_manual_review/Low |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| evidence-planner | iterative_verification | completed | 6b9030acb0f6: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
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
| evidence-planner | iterative_verification | completed | 44fca7af5aec: 2 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 6
- Reviewed findings: 5
- Validation artifacts: 0
- Evidence graphs: 6
- Evidence ledger entries: 37

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 0 | 0.50s | Rule scanner completed with 0 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\express\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 48 | 14.38s | Semgrep completed with 48 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\express\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 0.68s | Gitleaks completed with 0 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\express\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 124 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Rejected | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 189 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 199 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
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

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | actions/checkout@v4 是 GitHub 官方维护的 Action，其标签 v4 由 GitHub 官方控制，具有严格的发布流程和不可变性保障。该工作流仅用于 CI 测试，不涉及生产环境或敏感数据，实际风险极低。CWE-1357 适用于不可信来源的依赖，但官方 Action 的信任级别远高于第三方，因此该发现属于误报。 |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:124 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | actions/checkout@v4 是 GitHub 官方维护的 Action，其标签 v4 由 GitHub 官方控制，具有严格的发布流程和不可变性保障。该工作流仅用于 CI 测试，不涉及生产环境或敏感数据，实际风险极低。CWE-1357 适用于不可信来源的依赖，但官方 Action 的信任级别远高于第三方，因此该发现属于误报。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_review | propagation | medium | 0.33 → 0.33 | 0.0000 | 单轮 LLM 复核验证传播路径 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: actions/checkout@v4 是 GitHub 官方维护的 Action，其标签 v4 由 GitHub 官方控制，具有严格的发布流程和不可变性保障。该工作流仅用于 CI 测试，不涉及生产环境或敏感数据，实际风险极低。CWE-1357 适用于不可信来源的依赖，但官方 Action 的信任级别远高于第三方，因此该发现属于误报。
- Risk adjustment: 该发现应标记为信息性提示，无需修复。

Review evidence chain:

- 第一轮判断: GitHub Actions 中使用可变的标签引用（如 actions/checkout@v4）确实存在供应链攻击风险，因为标签所有者可以随时将 v4 指向包含恶意代码的新提交。虽然 actions/checkout 是官方且维护良好的 Action，被篡改的风险相对较低，但从严格的安全合规角度来看，未固定为不可变的完整 commit SHA 即构成 CWE-1357 缺陷。
- 第二轮质疑: 第一轮结论将未固定为完整 commit SHA 的 actions/checkout@v4 标记为 CWE-1357 真实漏洞，但忽略了关键事实：actions/checkout 是 GitHub 官方维护的 Action，其标签 v4 由 GitHub 官方控制，且 GitHub 对官方 Action 有严格的发布流程和不可变性保障。此外，该工作流仅用于测试 Express 项目本身，不涉及生产环境或敏感数据，攻击面极低。因此，该发现属于误报。
- 扫描器在 .github/workflows/ci.yml 第 124 行匹配到 actions/checkout@v4，使用了可变的标签引用 v4
- actions/checkout 是 GitHub 官方 Action，其标签由 GitHub 官方管理，具有不可变性和安全性保障
- 该工作流仅用于 CI 测试，不涉及部署、机密或生产环境，实际风险极低
- CWE-1357 适用于不可信来源的依赖，但官方 Action 的信任级别远高于第三方

Validation plan:

- 确认 actions/checkout@v4 在 GitHub 官方市场中的维护状态
- 检查项目是否使用了其他第三方 Action 且未固定 SHA，以评估整体风险

Possible false-positive conditions:

- 第一轮结论未考虑 actions/checkout 的官方性和高信任度
- 未评估工作流实际用途和敏感度，导致风险误判
- 第一轮结论未考虑 actions/checkout 的官方性和高信任度
- 未评估工作流实际用途和敏感度，导致风险误判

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

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:189 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 扫描器发现 actions/upload-artifact@v3 使用了可变标签，存在供应链劫持风险。但 actions/upload-artifact 是 GitHub 官方维护的 Action，其标签被恶意重定向的可能性极低。工作流仅用于上传覆盖率数据，保留期仅 1 天，敏感度低。缺乏实际攻击路径证据，且官方可能已推荐使用 SHA 固定，但需人工确认。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:189 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Unknown | medium | 扫描器发现 actions/upload-artifact@v3 使用了可变标签，存在供应链劫持风险。但 actions/upload-artifact 是 GitHub 官方维护的 Action，其标签被恶意重定向的可能性极低。工作流仅用于上传覆盖率数据，保留期仅 1 天，敏感度低。缺乏实际攻击路径证据，且官方可能已推荐使用 SHA 固定，但需人工确认。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-73: the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server. Use a built-in path canonicalization |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_review | propagation | medium | 0.33 → 0.33 | 0.0000 | 单轮 LLM 复核验证传播路径 |
| 2 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 3 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 扫描器发现 actions/upload-artifact@v3 使用了可变标签，存在供应链劫持风险。但 actions/upload-artifact 是 GitHub 官方维护的 Action，其标签被恶意重定向的可能性极低。工作流仅用于上传覆盖率数据，保留期仅 1 天，敏感度低。缺乏实际攻击路径证据，且官方可能已推荐使用 SHA 固定，但需人工确认。
- Risk adjustment: 降低至 Low。实际攻击路径不清晰，且官方维护的 Action 被劫持概率极低，原始 Medium 评级过高。

Review evidence chain:

- 第一轮判断: 扫描器准确识别出 GitHub Actions 工作流中使用了可变的标签引用（actions/upload-artifact@v3）。在供应链安全中，标签（如v3）可以被维护者随时重定向到不同的提交，存在被劫持以执行恶意代码的风险，最佳实践是将其固定为不可变的完整 40 字符 commit SHA。
- 第二轮质疑: 第一轮结论认为使用可变标签@v3存在供应链劫持风险，但缺乏实际攻击路径证据。该工作流仅用于上传代码覆盖率报告，且retention-days设为1，敏感度低。此外，actions/upload-artifact是GitHub官方维护的Action，其标签被重定向的可能性极低。因此，该发现更可能是误报，但需人工确认官方维护策略。
- 扫描器匹配到 .github/workflows/ci.yml 第 189 行使用 actions/upload-artifact@v3，标签 v3 为可变引用。
- actions/upload-artifact 是 GitHub 官方 Action，通常由 GitHub 团队维护，标签指向稳定版本，重定向风险极低。
- 工作流上下文：仅上传覆盖率数据，retention-days:1，数据敏感度低，攻击者收益有限。
- 未发现任何实际劫持案例或该 Action 被篡改的证据。

Validation plan:

- 访问 https://github.com/actions/upload-artifact 查看 v3 标签是否指向固定 commit SHA，或官方文档是否推荐使用 SHA 固定。
- 检查仓库是否启用了 Dependabot 或 Renovate 等自动更新工具，若已启用则标签可能被自动更新为 SHA，风险已缓解。
- 若需进一步验证，可在本地执行 `gh api repos/actions/upload-artifact/git/refs/tags/v3 --jq '.object.sha'` 获取当前 SHA，确认其是否为完整 40 字符哈希。

Possible false-positive conditions:

- 若actions/upload-artifact的v3标签确实指向可变分支（如main），且官方未提供不可变引用，则风险存在，但概率极低
- 若该工作流被攻击者利用，需同时满足：Action维护者账号被攻破、恶意代码被注入、且攻击者能利用覆盖率数据窃取敏感信息，条件苛刻
- 若 actions/upload-artifact 的 v3 标签确实指向可变分支（如 main），且官方未提供不可变引用，则风险存在，但概率极低。
- 若该工作流被攻击者利用，需同时满足：Action 维护者账号被攻破、恶意代码被注入、且攻击者能利用覆盖率数据窃取敏感信息，条件苛刻。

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

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:199 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 扫描器检测到 GitHub Actions 工作流中使用了可变标签引用（如 @v3、@v4），这确实是一种安全最佳实践违规，但缺乏实际攻击路径和部署上下文。该工作流文件位于 test 目录下，可能仅为测试用途，且运行时画像显示无可靠启动命令，入口数量为 0，表明项目可能未被实际部署。此外，GitHub 官方 Actions 的标签通常受保护，被恶意覆盖的可能性极低。因此，无法确认该漏洞是否可达或可被利用。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:199 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Unknown | medium | 扫描器检测到 GitHub Actions 工作流中使用了可变标签引用（如 @v3、@v4），这确实是一种安全最佳实践违规，但缺乏实际攻击路径和部署上下文。该工作流文件位于 test 目录下，可能仅为测试用途，且运行时画像显示无可靠启动命令，入口数量为 0，表明项目可能未被实际部署。此外，GitHub 官方 Actions 的标签通常受保护，被恶意覆盖的可能性极低。因此，无法确认该漏洞是否可达或可被利用。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-73: the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server. Use a built-in path canonicalization |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_review | propagation | medium | 0.33 → 0.33 | 0.0000 | 单轮 LLM 复核验证传播路径 |
| 2 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 3 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 扫描器检测到 GitHub Actions 工作流中使用了可变标签引用（如 @v3、@v4），这确实是一种安全最佳实践违规，但缺乏实际攻击路径和部署上下文。该工作流文件位于 test 目录下，可能仅为测试用途，且运行时画像显示无可靠启动命令，入口数量为 0，表明项目可能未被实际部署。此外，GitHub 官方 Actions 的标签通常受保护，被恶意覆盖的可能性极低。因此，无法确认该漏洞是否可达或可被利用。
- Risk adjustment: 降低为 Low。由于缺乏实际攻击路径和部署证据，且目标为官方 Actions，风险较低。

Review evidence chain:

- 第一轮判断: GitHub Actions 中使用可变的标签或分支引用（如 @v3 或 @v4）确实存在供应链攻击风险，因为标签可以被强制推送覆盖指向恶意提交。将第三方 Action 固定到不可变的完整 40 字符 commit SHA 是业界的最佳安全实践，该扫描结果准确指出了这一风险。
- 第二轮质疑: 第一轮结论认为使用可变标签（如 @v3、@v4）存在供应链攻击风险，但缺乏实际攻击路径的证明。首先，GitHub 官方 Actions（如 actions/checkout）的标签通常由 GitHub 维护，被强制推送覆盖的可能性极低，且 GitHub 有保护机制。其次，该仓库的 workflow 文件位于 test 目录下，可能并非生产环境使用的实际 CI 配置，而是测试文件。此外，运行时画像显示无可靠启动命令，入口数量为 0，表明该项目可能未被实际部署，因此风险不可达。证据缺口包括：未验证这些 workflow 文件是否被实际触发执行，未确认标签是否可被外部攻击者控制，未检查是否有其他安全控制（如分支保护规则、签名验证）。
- 代码位置 .github/workflows/ci.yml:199 使用了 actions/checkout@v4，属于可变标签引用
- 代码位置 .github/workflows/ci.yml:189 和 206 分别使用了 actions/upload-artifact@v3 和 actions/download-artifact@v3，同样存在可变引用风险
- Semgrep 规则 yaml.github-actions.security.github-actions-mutable-action-tag 匹配了此类模式
- 运行时画像显示无可靠启动命令，入口数量为 0，表明项目可能未被实际部署，攻击路径不可达
- workflow 文件位于 test 目录下，可能仅为测试用途，非生产 CI 配置
- 未提供证据证明攻击者能够强制推送覆盖 actions/checkout 或 actions/upload-artifact 的标签

Validation plan:

- 检查 .github/workflows/ci.yml 是否被实际用于生产 CI（例如查看仓库的 Actions 选项卡是否有运行记录）
- 确认 actions/checkout 和 actions/upload-artifact 的标签是否由 GitHub 官方维护，并验证其是否启用了标签保护（如不可变标签）
- 检查仓库是否有分支保护规则或签名要求，防止恶意标签推送
- 如果 workflow 文件仅用于测试，则风险不适用

Possible false-positive conditions:

- 如果这些 workflow 文件是测试用例而非实际 CI 配置，则扫描结果为误报
- GitHub 官方 Actions 的标签通常受保护，被劫持概率极低
- 即使标签可变，攻击者仍需先获得仓库写入权限才能推送恶意标签，这本身是更严重的安全问题
- 如果这些 workflow 文件是测试用例而非实际 CI 配置，则扫描结果为误报
- GitHub 官方 Actions 的标签通常受保护，被劫持概率极低
- 即使标签可变，攻击者仍需先获得仓库写入权限才能推送恶意标签，这本身是更严重的安全问题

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
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-315: The product stores sensitive information in cleartext in a cookie.  Attackers can use widely-available tools to view the cookie and read the sensitive information. Even if the information is encoded i |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/application.js:634 |
| semgrep | risky_sink | Supported | low | Semgrep rule `problem-based-packs.insecure-transport.js-node.using-http-server.using-http-server` matched this code location. |
| knowledge-base-agent | missing_guard | Supported | low | CWE-311: The product does not encrypt sensitive or critical information before storage or transmission. Mitigations: Clearly specify which data or resources are valuable enough that they should be protected by |
| knowledge-base-agent | missing_guard | Supported | low | CWE-1428: The product provides or relies on use of HTTP communications when HTTPS is available.  Mitigations: Explicitly require HTTPS or another mechanism that ensures that communication is encrypted [REF-1464 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-315: The product stores sensitive information in cleartext in a cookie.  Attackers can use widely-available tools to view the cookie and read the sensitive information. Even if the information is encoded i |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
