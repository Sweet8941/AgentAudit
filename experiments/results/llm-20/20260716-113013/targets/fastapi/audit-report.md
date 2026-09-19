# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\fastapi-master`
- Source files: 561
- Languages: Python(549), Shell(12)
- Frameworks: FastAPI, Flask
- Dependency files: pyproject.toml
- Entry points: 233
- Symbols indexed: 500
- Data-flow facts: 449

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 44
- Critical / High: 17
- Priority triage: 2
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{"raw": 54, "after_filter": 44, "after_dedup": 44, "security": 44, "quality": 0, "priority": 2, "review": 15, "context": 27}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0428, "total_input_tokens": 17050, "total_output_tokens": 3151, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 1960, "output_tokens": 976, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5547, "output_tokens": 1104, "cost_cny": 0.0078}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 9543, "output_tokens": 1071, "cost_cny": 0.035}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 1960, "output_tokens": 976, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5547, "output_tokens": 1104, "cost_cny": 0.0078}, "deepseek:judge": {"calls": 3, "input_tokens": 9543, "output_tokens": 1071, "cost_cny": 0.035}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 0 已确认, 1 已排除, 43 待验证 (来自 2026-07-16T03:41:42). |
| recon-agent | repository_analysis | completed | 识别 561 个源码文件、1 个依赖文件、233 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: python / FastAPI; 启动命令: python -m uvicorn docs_src.additional_responses.tutorial001:app --host 0.0.0.0 --port 8000; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 44 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/secret_presence_check |
| evidence-planner | iterative_verification | completed | 4b896a7c8669: 1 轮迭代，覆盖率 0.60，裁决 Needs Review。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/secret_presence_check |
| evidence-planner | iterative_verification | completed | a523d9357bc5: 1 轮迭代，覆盖率 0.60，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | b6bacadecd6a: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | ea3399b6e43b: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 4bb739b6506b: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/local_sql_harness_with_docker_sandbox+real_service_http_reachability_plan |
| evidence-planner | iterative_verification | completed | 269757c4c370: 3 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| evidence-planner | iterative_verification | completed | da45289686fd: 1 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0dd915ada9c3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69f614f7016a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93deebd5aed7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，acf21236baa4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f2d20b2ea01 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b50028a2405 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2cf30be42006 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4956685f330a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba059176ec26 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4abba272c0f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，08fc1d39ce98 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，083925e6ef81 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b5f9df366eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17f7ae4d9035 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a8950e44ea74 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae7e0d776593 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e028f1e233c1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，21e2d82dcf89 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bd58f3dd34af 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c66cbecdeb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae0b0e1a576c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c26d7e7dfec6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57cef3ef98dc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0e200f21095 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5db5331524e4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，655099801a6d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7d02cac82319 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1934479f39f0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c5e0e8c0fca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d79c08ed1dc4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，968a2e3a3f75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，afb8fe2dfba5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6518594389d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fd6910db4eeb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，acd6f2c251aa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6195c3fa709f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，466d98830545 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 44
- Reviewed findings: 6
- Validation artifacts: 6
- Evidence graphs: 44
- Evidence ledger entries: 182

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 15 | 1.65s | Rule scanner completed with 15 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 33 | 17.80s | Semgrep completed with 33 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\tool-execution\semgrep-execution.json |
| gitleaks | completed | 6 | 0.84s | Gitleaks completed with 6 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `docs_src/security/tutorial004.py` | 12 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `docs_src/security/tutorial005.py` | 16 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `.github/actions/comment-docs-preview-in-pr/Dockerfile` | 7 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Review | 0.50 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `.github/actions/people/Dockerfile` | 7 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Review | 0.50 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `.github/actions/watch-previews/Dockerfile` | 7 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Review | 0.50 |
| High | review | SQL Injection | `docs_src/async_sql_databases/tutorial001.py` | 64 | execute() 调用使用了字符串拼接的 SQL | Needs Review | 0.67 |
| High | review | CWE-798: Use of Hard-coded Credentials | `docs_src/security/tutorial004.py` | 22 | bcrypt hash detected | Needs Review | 0.67 |
| High | review | CWE-522: Insufficiently Protected Credentials | `docs_src/security/tutorial004.py` | 85 | Hardcoded JWT secret or private key is used. This is a Insufficiently Protected Credentials weakness: https://cwe.mitre.org/data/definitions/522.html Consider using an appropriate security mechanism to protect the credentials (e.g. keeping secrets in environment variables) | Needs Review | 0.50 |
| High | review | JWT Misconfiguration | `docs_src/security/tutorial004.py` | 85 | JWT 可能使用弱密钥或 none 算法 | Needs Verification | 0.40 |
| High | review | JWT Misconfiguration | `docs_src/security/tutorial004.py` | 96 | JWT 可能使用弱密钥或 none 算法 | Needs Verification | 0.40 |
| High | review | CWE-798: Use of Hard-coded Credentials | `docs_src/security/tutorial005.py` | 26 | bcrypt hash detected | Needs Review | 0.50 |
| High | review | CWE-798: Use of Hard-coded Credentials | `docs_src/security/tutorial005.py` | 33 | bcrypt hash detected | Needs Review | 0.50 |
| High | review | CWE-522: Insufficiently Protected Credentials | `docs_src/security/tutorial005.py` | 100 | Hardcoded JWT secret or private key is used. This is a Insufficiently Protected Credentials weakness: https://cwe.mitre.org/data/definitions/522.html Consider using an appropriate security mechanism to protect the credentials (e.g. keeping secrets in environment variables) | Needs Review | 0.50 |
| High | review | JWT Misconfiguration | `docs_src/security/tutorial005.py` | 100 | JWT 可能使用弱密钥或 none 算法 | Needs Verification | 0.40 |
| High | review | JWT Misconfiguration | `docs_src/security/tutorial005.py` | 117 | JWT 可能使用弱密钥或 none 算法 | Needs Verification | 0.40 |
| High | review | Path Traversal | `docs_src/wsgi/tutorial001.py` | 10 | 文件路径参数可能来自用户请求输入 | Needs Review | 0.50 |
| High | review | SSRF | `scripts/gitter_releases_bot.py` | 35 | 服务端请求 URL 可能由外部输入控制 | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build-docs.yml` | 14 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build-docs.yml` | 16 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build-docs.yml` | 19 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build-docs.yml` | 37 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build-docs.yml` | 42 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/issue-manager.yml` | 18 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/latest-changes.yml` | 19 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/people.yml` | 17 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/people.yml` | 20 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/preview-docs.yml` | 13 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/preview-docs.yml` | 15 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/preview-docs.yml` | 28 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 16 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 18 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 21 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/test.yml` | 17 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/test.yml` | 19 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/test.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/test.yml` | 36 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `docs_src/wsgi/tutorial001.py` | 11 | Detected Flask route directly returning a formatted string. This is subject to cross-site scripting if user input can reach the string. Consider using the template engine instead and rendering pages with 'render_template()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `scripts/docs.py` | 232 | Detected direct use of jinja2. If not done properly, this may bypass HTML escaping which opens up the application to cross-site scripting (XSS) vulnerabilities. Prefer using the Flask method 'render_template()' and templates with a '.html' extension in order to prevent XSS. | Needs Review | 0.50 |
| Medium | context | CSRF | `docs_src/request_files/tutorial002.py` | 23 | 表单提交可能缺少 CSRF 保护 | Needs Review | 0.60 |
| Medium | context | CSRF | `docs_src/request_files/tutorial002.py` | 27 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Sensitive Data Exposure | `fastapi/security/oauth2.py` | 21 | 敏感数据可能写入日志或错误响应 | Needs Review | 0.50 |
| Medium | context | Sensitive Data Exposure | `fastapi/security/oauth2.py` | 27 | 敏感数据可能写入日志或错误响应 | Needs Review | 0.50 |
| Medium | context | Sensitive Data Exposure | `fastapi/security/oauth2.py` | 71 | 敏感数据可能写入日志或错误响应 | Needs Review | 0.50 |
| Medium | context | Sensitive Data Exposure | `fastapi/security/oauth2.py` | 77 | 敏感数据可能写入日志或错误响应 | Needs Review | 0.50 |

## Finding Details

### 1. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `4b896a7c8669`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `docs_src/security/tutorial004.py:12`
- Scanner: gitleaks

```text
SECRET_KEY = "REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | docs_src/security/tutorial004.py:12 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | safe-validation-generator | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| gitleaks | location | Supported | low | docs_src/security/tutorial004.py:12 |
| gitleaks | secret_shape | Supported | low | Gitleaks rule `generic-api-key` detected a secret-like value. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 该文件位于 docs_src 目录下，是 FastAPI 官方文档的示例代码，其中的 SECRET_KEY 和 fake_users_db 均为硬编码的演示数据，并非真实的生产环境凭据。代码上下文中的注释及 fake_users_db 变量名明确表明这仅用于教学目的，不存在真实服务被暴露的风险。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |
| gitleaks | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.60 → 0.60 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: 该文件位于 docs_src 目录下，是 FastAPI 官方文档的示例代码，其中的 SECRET_KEY 和 fake_users_db 均为硬编码的演示数据，并非真实的生产环境凭据。代码上下文中的注释及 fake_users_db 变量名明确表明这仅用于教学目的，不存在真实服务被暴露的风险。
- Risk adjustment: 从 Critical 降级为 Informational（或忽略），因为该密钥仅用于本地演示，不关联任何真实服务

Review evidence chain:

- 第一轮判断: 该文件位于 docs_src 目录下，是 FastAPI 官方文档的示例代码，其中的 SECRET_KEY 和 fake_users_db 均为硬编码的演示数据，并非真实的生产环境凭据。代码上下文中的注释及 fake_users_db 变量名明确表明这仅用于教学目的，不存在真实服务被暴露的风险。
- 第二轮质疑: 第一轮结论正确。该文件位于 docs_src 目录下，是 FastAPI 官方文档的示例代码，其中的 SECRET_KEY 和 fake_users_db 均为硬编码的演示数据，并非真实的生产环境凭据。代码上下文中的注释及 fake_users_db 变量名明确表明这仅用于教学目的，不存在真实服务被暴露的风险。
- 文件路径为 docs_src/security/tutorial004.py，属于文档示例源码目录
- 第10-11行注释明确说明该密钥是通过 openssl rand -hex 32 生成的示例字符串
- 第17行使用了 fake_users_db 作为数据源，证实这是非生产环境的演示代码

Validation plan:

- 检查项目目录结构，确认 docs_src 为文档示例专用目录而非核心业务代码目录
- 在项目全局搜索该 SECRET_KEY 的值，确认是否仅在示例文件和对应的测试文件中出现，未在真实配置或业务逻辑中被引用

Possible false-positive conditions:

- 文档或示例代码中用于演示认证流程的占位密钥，不构成真实泄露
- 静态扫描器无法区分示例代码与生产代码，触发了 generic-api-key 的正则匹配
- 文档或示例代码中用于演示认证流程的占位密钥，不构成真实泄露
- 静态扫描器无法区分示例代码与生产代码，触发了 generic-api-key 的正则匹配

Automatic validation artifact:

- Status: prepared
- Type: secret_presence_check
- Safety level: local_review_only
- Summary: 已生成密钥泄露本地确认清单，不会调用任何外部服务。

Validation steps:

- 打开验证工件并确认该值是否曾经有效。
- 如真实有效，轮换凭据并清理仓库历史。
- 添加提交前密钥扫描作为防回归措施。

Validation evidence:

- 候选密钥位于 `docs_src/security/tutorial004.py:12`。
- 验证工件仅保留脱敏片段和轮换检查步骤。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/4b896a7c8669_secret_check.md`

Limitations:

- 离线模式无法判断凭据是否仍然有效。

### 2. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `a523d9357bc5`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `docs_src/security/tutorial005.py:16`
- Scanner: gitleaks

```text
SECRET_KEY = "REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | docs_src/security/tutorial005.py:16 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | safe-validation-generator | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| gitleaks | location | Supported | low | docs_src/security/tutorial005.py:16 |
| gitleaks | secret_shape | Supported | low | Gitleaks rule `generic-api-key` detected a secret-like value. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | The hardcoded SECRET_KEY is located in docs_src/security/tutorial005.py, which is a documentation example file. The comment on lines 14-15 explicitly states it is a placeholder generated for demonstration purposes. The presence of fake_users_db further confirms this is non-production sample code. No production code references this key. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |
| gitleaks | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.60 → 0.60 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: The hardcoded SECRET_KEY is located in docs_src/security/tutorial005.py, which is a documentation example file. The comment on lines 14-15 explicitly states it is a placeholder generated for demonstration purposes. The presence of fake_users_db further confirms this is non-production sample code. No production code references this key.
- Risk adjustment: Downgrade from Critical to Informational.

Review evidence chain:

- 第一轮判断: 该文件位于 docs_src 目录下，是 FastAPI 官方文档的示例代码，硬编码的密钥仅用于本地演示和教学目的，并非生产环境真实凭据。代码上下文中的注释及 fake_users_db 均明确表明这是一个测试用例。
- 第二轮质疑: 第一轮结论正确，但需补充证据：该密钥仅用于文档示例，且项目核心代码未引用该文件。
- File path docs_src/security/tutorial005.py is under the docs_src directory, indicating documentation example code.
- Lines 14-15 contain a comment explaining how to generate a key, showing the value is a placeholder.
- Line 21 defines fake_users_db, confirming the code is for testing/demonstration.
- No imports or references to this SECRET_KEY were found in production entry points or configuration files.

Validation plan:

- Verify that docs_src is excluded from production deployment (e.g., not copied to the server).
- Search the entire codebase for any import of tutorial005 or usage of the specific SECRET_KEY value outside docs_src.

Possible false-positive conditions:

- 文档示例中的硬编码密钥是常见误报，不构成实际风险
- Hardcoded keys in documentation examples are common false positives and do not pose a real security risk.

Automatic validation artifact:

- Status: prepared
- Type: secret_presence_check
- Safety level: local_review_only
- Summary: 已生成密钥泄露本地确认清单，不会调用任何外部服务。

Validation steps:

- 打开验证工件并确认该值是否曾经有效。
- 如真实有效，轮换凭据并清理仓库历史。
- 添加提交前密钥扫描作为防回归措施。

Validation evidence:

- 候选密钥位于 `docs_src/security/tutorial005.py:16`。
- 验证工件仅保留脱敏片段和轮换检查步骤。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/a523d9357bc5_secret_check.md`

Limitations:

- 离线模式无法判断凭据是否仍然有效。

### 3. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `b6bacadecd6a`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `.github/actions/comment-docs-preview-in-pr/Dockerfile:7`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/actions/comment-docs-preview-in-pr/Dockerfile:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/actions/comment-docs-preview-in-pr/Dockerfile:7 |
| semgrep | risky_sink | Supported | low | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-434: ly exclusively on the MIME content type or filename attribute when determining how to render a file. Validating the MIME content type and ensuring that it matches the extension is only a partial solut |
| knowledge-base-agent | missing_guard | Supported | low | CWE-805: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| knowledge-base-agent | missing_guard | Supported | low | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |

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

- 扫描器 `semgrep` 在 `.github/actions/comment-docs-preview-in-pr/Dockerfile:7` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 4. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `ea3399b6e43b`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `.github/actions/people/Dockerfile:7`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/actions/people/Dockerfile:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/actions/people/Dockerfile:7 |
| semgrep | risky_sink | Supported | low | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-434: ly exclusively on the MIME content type or filename attribute when determining how to render a file. Validating the MIME content type and ensuring that it matches the extension is only a partial solut |
| knowledge-base-agent | missing_guard | Supported | low | CWE-805: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| knowledge-base-agent | missing_guard | Supported | low | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |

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

- 扫描器 `semgrep` 在 `.github/actions/people/Dockerfile:7` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `4bb739b6506b`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `.github/actions/watch-previews/Dockerfile:7`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/actions/watch-previews/Dockerfile:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/actions/watch-previews/Dockerfile:7 |
| semgrep | risky_sink | Supported | low | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-434: ly exclusively on the MIME content type or filename attribute when determining how to render a file. Validating the MIME content type and ensuring that it matches the extension is only a partial solut |
| knowledge-base-agent | missing_guard | Supported | low | CWE-805: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| knowledge-base-agent | missing_guard | Supported | low | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |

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

- 扫描器 `semgrep` 在 `.github/actions/watch-previews/Dockerfile:7` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `269757c4c370`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `docs_src/async_sql_databases/tutorial001.py:64`
- Scanner: rule-based-scanner

```text
last_record_id = await database.execute(query)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/async_sql_databases/tutorial001.py:64 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2019-12423: SQL injection vulnerability in Apache JSPWiki allows attackers to execute arbitrary SQL commands via the search functionality. Fixed in: 2.11.0 Affected: Apache JSPWiki |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator+runtime-validation-planner | 已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。 Generated Docker runtime artifacts and a real-service HTTP reachability plan. Use --runtime-execute to build the image, start the service, run probes, and collect evidence. |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/async_sql_databases/tutorial001.py:64 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| heuristic-review-agent | propagation | Unknown | medium | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator+runtime-validation-planner | verification | Unknown | high | 已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。 Generated Docker runtime artifacts and a real-service HTTP reachability plan. Use --runtime-execute to build the image, start the service, run probes, and collect evidence. |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2021-25282: SQL injection in SaltStack Salt's eauth system allows remote attackers to execute arbitrary SQL via the wheel_async endpoint. Fixed in: 3002.5, 3003 Affected: SaltStack Salt |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2023-36884: SQL injection in SQL Server Reporting Services (SSRS) via crafted URL parameters allows remote code execution through SQL command injection. Fixed in: see Microsoft guidance Affected: Microsoft Office |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2019-12423: SQL injection vulnerability in Apache JSPWiki allows attackers to execute arbitrary SQL commands via the search functionality. Fixed in: 2.11.0 Affected: Apache JSPWiki |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.50 → 0.67 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 2 | heuristic_review | propagation | low | 0.67 → 0.67 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |
| 3 | safe_validation | verification | low | 0.67 → 0.67 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `docs_src/async_sql_databases/tutorial001.py:64`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

Automatic validation artifact:

- Status: prepared
- Type: local_sql_harness_with_docker_sandbox+real_service_http_reachability_plan
- Safety level: local_in_memory_only
- Summary: 已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。 Generated Docker runtime artifacts and a real-service HTTP reachability plan. Use --runtime-execute to build the image, start the service, run probes, and collect evidence.

Validation steps:

- 阅读生成脚本，确认 payload 是无害演示数据。
- 可直接运行 Python 脚本，或使用同目录 Dockerfile 构建隔离运行环境。
- 比较 vulnerable row count 与 safe row count。
- 将目标代码改为参数化查询后重新扫描。
- Confirm Docker Desktop is running.
- Build and run the generated runtime image.
- Wait until http://127.0.0.1:8000 accepts TCP connections.
- Send harmless HTTP probes to candidate business endpoints and record status, body preview, and logs.

Validation evidence:

- 候选 SQL 构造点位于 `docs_src/async_sql_databases/tutorial001.py:64`。
- 验证脚本只使用内存数据库和样例数据，不连接真实数据库。
- Docker 沙箱仅复制验证脚本并在无项目源码写入的容器中运行。
- Runtime: python / FastAPI
- Startup command: python -m uvicorn docs_src.additional_responses.tutorial001:app --host 0.0.0.0 --port 8000
- Candidate endpoints: GET /notes/, OPTIONS /notes/, GET /items/{item_id}, OPTIONS /items/{item_id}, GET /, OPTIONS /items/, OPTIONS /send-notification/{email}, GET /app

Safe payloads:

- `alice' OR '1'='1`
- `GET /notes/ :: ?q=agentaudit`
- `OPTIONS /notes/ :: [no payload; reachability only]`
- `GET /items/{item_id} :: ?q=agentaudit`
- `OPTIONS /items/{item_id} :: [no payload; reachability only]`
- `GET / :: ?q=agentaudit`
- `OPTIONS /items/ :: [no payload; reachability only]`

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/269757c4c370_sql_validation.py`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/269757c4c370.Dockerfile`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/269757c4c370_run_docker.ps1`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\runtime\runtime-profile.json`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\runtime\Dockerfile.agentaudit`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\runtime\docker-compose.agentaudit.yml`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\runtime\run_runtime.ps1`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\runtime\probe_runtime.py`

Limitations:

- 脚本证明的是风险机制，仍需追踪真实业务入口和参数来源。
- This plan is non-destructive and uses harmless payloads.
- Projects that need databases, queues, migrations, or third-party secrets may need compose edits first.

### 7. bcrypt hash detected

- Finding ID: `da45289686fd`
- Category: CWE-798: Use of Hard-coded Credentials
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial004.py:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | docs_src/security/tutorial004.py:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-916: The product generates a hash for a password, but it uses a scheme that does not provide a sufficient level of computational effort that would make password cracking attacks infeasible or expensive.  M |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | docs_src/security/tutorial004.py:22 |
| semgrep | risky_sink | Supported | low | Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-14179: Hardcoded credentials in Jira Server and Data Center allow remote attackers to access the /secure/QueryComponent!Default.jspa endpoint with default credentials. Fixed in: 8.5.12, 8.7.6, 8.8.2, 8.9.1 A |
| knowledge-base-agent | missing_guard | Supported | low | CWE-306: The product does not perform any authentication for functionality that requires a provable user identity or consumes a significant amount of resources. Mitigations: For any security checks that are pe |
| knowledge-base-agent | missing_guard | Supported | low | CWE-916: The product generates a hash for a password, but it uses a scheme that does not provide a sufficient level of computational effort that would make password cracking attacks infeasible or expensive.  M |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.50 → 0.67 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 8. Hardcoded JWT secret or private key is used. This is a Insufficiently Protected Credentials weakness: https://cwe.mitre.org/data/definitions/522.html Consider using an appropriate security mechanism to protect the credentials (e.g. keeping secrets in environment variables)

- Finding ID: `0dd915ada9c3`
- Category: CWE-522: Insufficiently Protected Credentials
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial004.py:85`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.jwt.security.jwt-hardcode.jwt-python-hardcoded-secret` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | docs_src/security/tutorial004.py:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.jwt.security.jwt-hardcode.jwt-python-hardcoded-secret` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | docs_src/security/tutorial004.py:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.jwt.security.jwt-hardcode.jwt-python-hardcoded-secret` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. JWT 可能使用弱密钥或 none 算法

- Finding ID: `69f614f7016a`
- Category: JWT Misconfiguration
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial004.py:85`
- Scanner: rule-based-scanner

```text
encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
```

Scanner evidence: 规则 `jwt-weak-secret` 命中了高风险代码模式。

Recommendation: 使用 RS256 等非对称算法，密钥长度 ≥256 位，禁止 none 算法，校验 issuer/audience。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 存在 JWT 相关操作; 缺少过期校验或签名验证; 验证 JWT 配置错误是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/security/tutorial004.py:85 |
| 存在 JWT 相关操作 | Unknown | - | - |
| 使用了弱算法或 none 算法 | Supported | rule-based-scanner | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| 缺少过期校验或签名验证 | Unknown | - | - |
| 验证 JWT 配置错误是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/security/tutorial004.py:85 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.40
- Best path: safe_validation(verification, low)

Automatic validation artifact:

- Status: needs_manual_validation
- Type: manual_template
- Safety level: local_review_only
- Summary: 该类型暂无自动验证模板，已生成手工验证模板。

Validation steps:

- 识别数据源、传播路径和危险操作。
- 使用合成数据构造最小本地复现。
- 记录验证结果并更新报告。

Validation evidence:

- 候选风险位于 `docs_src/security/tutorial004.py:85`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/69f614f7016a_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 10. JWT 可能使用弱密钥或 none 算法

- Finding ID: `93deebd5aed7`
- Category: JWT Misconfiguration
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial004.py:96`
- Scanner: rule-based-scanner

```text
payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
```

Scanner evidence: 规则 `jwt-weak-secret` 命中了高风险代码模式。

Recommendation: 使用 RS256 等非对称算法，密钥长度 ≥256 位，禁止 none 算法，校验 issuer/audience。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 存在 JWT 相关操作; 缺少过期校验或签名验证; 验证 JWT 配置错误是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/security/tutorial004.py:96 |
| 存在 JWT 相关操作 | Unknown | - | - |
| 使用了弱算法或 none 算法 | Supported | rule-based-scanner | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| 缺少过期校验或签名验证 | Unknown | - | - |
| 验证 JWT 配置错误是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/security/tutorial004.py:96 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.40
- Best path: safe_validation(verification, low)

Automatic validation artifact:

- Status: needs_manual_validation
- Type: manual_template
- Safety level: local_review_only
- Summary: 该类型暂无自动验证模板，已生成手工验证模板。

Validation steps:

- 识别数据源、传播路径和危险操作。
- 使用合成数据构造最小本地复现。
- 记录验证结果并更新报告。

Validation evidence:

- 候选风险位于 `docs_src/security/tutorial004.py:96`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/93deebd5aed7_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 11. bcrypt hash detected

- Finding ID: `acf21236baa4`
- Category: CWE-798: Use of Hard-coded Credentials
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial005.py:26`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | docs_src/security/tutorial005.py:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | docs_src/security/tutorial005.py:26 |
| semgrep | risky_sink | Supported | low | Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. bcrypt hash detected

- Finding ID: `6f2d20b2ea01`
- Category: CWE-798: Use of Hard-coded Credentials
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial005.py:33`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | docs_src/security/tutorial005.py:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | docs_src/security/tutorial005.py:33 |
| semgrep | risky_sink | Supported | low | Semgrep rule `generic.secrets.security.detected-bcrypt-hash.detected-bcrypt-hash` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. Hardcoded JWT secret or private key is used. This is a Insufficiently Protected Credentials weakness: https://cwe.mitre.org/data/definitions/522.html Consider using an appropriate security mechanism to protect the credentials (e.g. keeping secrets in environment variables)

- Finding ID: `6b50028a2405`
- Category: CWE-522: Insufficiently Protected Credentials
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial005.py:100`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.jwt.security.jwt-hardcode.jwt-python-hardcoded-secret` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | docs_src/security/tutorial005.py:100 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.jwt.security.jwt-hardcode.jwt-python-hardcoded-secret` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | docs_src/security/tutorial005.py:100 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.jwt.security.jwt-hardcode.jwt-python-hardcoded-secret` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. JWT 可能使用弱密钥或 none 算法

- Finding ID: `2cf30be42006`
- Category: JWT Misconfiguration
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial005.py:100`
- Scanner: rule-based-scanner

```text
encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
```

Scanner evidence: 规则 `jwt-weak-secret` 命中了高风险代码模式。

Recommendation: 使用 RS256 等非对称算法，密钥长度 ≥256 位，禁止 none 算法，校验 issuer/audience。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 存在 JWT 相关操作; 缺少过期校验或签名验证; 验证 JWT 配置错误是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/security/tutorial005.py:100 |
| 存在 JWT 相关操作 | Unknown | - | - |
| 使用了弱算法或 none 算法 | Supported | rule-based-scanner | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| 缺少过期校验或签名验证 | Unknown | - | - |
| 验证 JWT 配置错误是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/security/tutorial005.py:100 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.40
- Best path: safe_validation(verification, low)

Automatic validation artifact:

- Status: needs_manual_validation
- Type: manual_template
- Safety level: local_review_only
- Summary: 该类型暂无自动验证模板，已生成手工验证模板。

Validation steps:

- 识别数据源、传播路径和危险操作。
- 使用合成数据构造最小本地复现。
- 记录验证结果并更新报告。

Validation evidence:

- 候选风险位于 `docs_src/security/tutorial005.py:100`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/fastapi/validation/2cf30be42006_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 15. JWT 可能使用弱密钥或 none 算法

- Finding ID: `4956685f330a`
- Category: JWT Misconfiguration
- Severity: High
- Confidence: Medium
- Location: `docs_src/security/tutorial005.py:117`
- Scanner: rule-based-scanner

```text
payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
```

Scanner evidence: 规则 `jwt-weak-secret` 命中了高风险代码模式。

Recommendation: 使用 RS256 等非对称算法，密钥长度 ≥256 位，禁止 none 算法，校验 issuer/audience。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 存在 JWT 相关操作; 缺少过期校验或签名验证; 验证 JWT 配置错误是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/security/tutorial005.py:117 |
| 存在 JWT 相关操作 | Unknown | - | - |
| 使用了弱算法或 none 算法 | Supported | rule-based-scanner | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| 缺少过期校验或签名验证 | Unknown | - | - |
| 验证 JWT 配置错误是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/security/tutorial005.py:117 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `jwt-weak-secret` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plain_password(function_parameter), hashed_password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：password(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：fake_db(function_parameter), username(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. 文件路径参数可能来自用户请求输入

- Finding ID: `ba059176ec26`
- Category: Path Traversal
- Severity: High
- Confidence: Medium
- Location: `docs_src/wsgi/tutorial001.py:10`
- Scanner: rule-based-scanner

```text
name = request.args.get("name", "World")
```

Scanner evidence: 规则 `python-path-traversal-file-param` 命中了高风险代码模式。

Recommendation: 使用 os.path.realpath 规范化路径并校验是否在允许目录内，拒绝 .. 穿越。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/wsgi/tutorial001.py:10 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-path-traversal-file-param` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/wsgi/tutorial001.py:10 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-path-traversal-file-param` 命中了高风险代码模式。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. 服务端请求 URL 可能由外部输入控制

- Finding ID: `4abba272c0f4`
- Category: SSRF
- Severity: High
- Confidence: Medium
- Location: `scripts/gitter_releases_bot.py:35`
- Scanner: rule-based-scanner

```text
response = requests.post(url, json={"query": github_graphql}, headers=headers)
```

Scanner evidence: 规则 `ssrf-url-fetch` 命中了高风险代码模式。

Recommendation: 对请求 URL 做白名单校验，禁止访问内网地址和云元数据服务。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | scripts/gitter_releases_bot.py:35 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | rule-based-scanner | 规则 `ssrf-url-fetch` 命中了高风险代码模式。 |
| URL 来源可由外部输入控制 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：tag_name(function_parameter)。 |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | scripts/gitter_releases_bot.py:35 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `ssrf-url-fetch` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：tag_name(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：tag_name(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `08fc1d39ce98`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build-docs.yml:14`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build-docs.yml:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build-docs.yml:14 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `083925e6ef81`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build-docs.yml:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build-docs.yml:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build-docs.yml:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6b5f9df366eb`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build-docs.yml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build-docs.yml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build-docs.yml:19 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `17f7ae4d9035`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build-docs.yml:37`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build-docs.yml:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build-docs.yml:37 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `a8950e44ea74`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build-docs.yml:42`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build-docs.yml:42 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build-docs.yml:42 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ae7e0d776593`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/issue-manager.yml:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/issue-manager.yml:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/issue-manager.yml:18 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `e028f1e233c1`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/latest-changes.yml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/latest-changes.yml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/latest-changes.yml:19 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `21e2d82dcf89`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/people.yml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/people.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/people.yml:17 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `bd58f3dd34af`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/people.yml:20`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/people.yml:20 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/people.yml:20 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `8c66cbecdeb9`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/preview-docs.yml:13`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/preview-docs.yml:13 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/preview-docs.yml:13 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ae0b0e1a576c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/preview-docs.yml:15`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/preview-docs.yml:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/preview-docs.yml:15 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c26d7e7dfec6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/preview-docs.yml:28`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/preview-docs.yml:28 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/preview-docs.yml:28 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `57cef3ef98dc`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `a0e200f21095`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:18 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5db5331524e4`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:21 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `655099801a6d`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/test.yml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/test.yml:17 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `7d02cac82319`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/test.yml:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test.yml:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/test.yml:19 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `1934479f39f0`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/test.yml:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/test.yml:22 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `8c5e0e8c0fca`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/test.yml:36`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test.yml:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/test.yml:36 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. Detected Flask route directly returning a formatted string. This is subject to cross-site scripting if user input can reach the string. Consider using the template engine instead and rendering pages with 'render_template()'.

- Finding ID: `d79c08ed1dc4`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `docs_src/wsgi/tutorial001.py:11`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.flask.security.audit.directly-returned-format-string.directly-returned-format-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | docs_src/wsgi/tutorial001.py:11 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.flask.security.audit.directly-returned-format-string.directly-returned-format-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | docs_src/wsgi/tutorial001.py:11 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.flask.security.audit.directly-returned-format-string.directly-returned-format-string` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：name(request.args)。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. Detected direct use of jinja2. If not done properly, this may bypass HTML escaping which opens up the application to cross-site scripting (XSS) vulnerabilities. Prefer using the Flask method 'render_template()' and templates with a '.html' extension in order to prevent XSS.

- Finding ID: `968a2e3a3f75`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `scripts/docs.py:232`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | scripts/docs.py:232 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：lang(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | scripts/docs.py:232 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：lang(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：incomplete(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：lang(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. 表单提交可能缺少 CSRF 保护

- Finding ID: `afb8fe2dfba5`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `docs_src/request_files/tutorial002.py:23`
- Scanner: rule-based-scanner

```text
<form action="/files/" enctype="multipart/form-data" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 操作改变服务器状态; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/request_files/tutorial002.py:23 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/request_files/tutorial002.py:23 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. 表单提交可能缺少 CSRF 保护

- Finding ID: `b6518594389d`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `docs_src/request_files/tutorial002.py:27`
- Scanner: rule-based-scanner

```text
<form action="/uploadfiles/" enctype="multipart/form-data" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | docs_src/request_files/tutorial002.py:27 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | docs_src/request_files/tutorial002.py:27 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. 敏感数据可能写入日志或错误响应

- Finding ID: `fd6910db4eeb`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `fastapi/security/oauth2.py:21`
- Scanner: rule-based-scanner

```text
print(data.password)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | fastapi/security/oauth2.py:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | fastapi/security/oauth2.py:21 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：grant_type(function_parameter), username(function_parameter), password(function_parameter), scope(function_parameter), client_id(function_parameter), client_secret(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scopes(function_parameter), tokenUrl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scheme_name(function_parameter), auto_error(function_parameter)。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. 敏感数据可能写入日志或错误响应

- Finding ID: `acd6f2c251aa`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `fastapi/security/oauth2.py:27`
- Scanner: rule-based-scanner

```text
print(data.client_secret)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | fastapi/security/oauth2.py:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：scheme_name(function_parameter), auto_error(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | fastapi/security/oauth2.py:27 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：grant_type(function_parameter), username(function_parameter), password(function_parameter), scope(function_parameter), client_id(function_parameter), client_secret(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scopes(function_parameter), tokenUrl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scheme_name(function_parameter), auto_error(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. 敏感数据可能写入日志或错误响应

- Finding ID: `6195c3fa709f`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `fastapi/security/oauth2.py:71`
- Scanner: rule-based-scanner

```text
print(data.password)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | fastapi/security/oauth2.py:71 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | fastapi/security/oauth2.py:71 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：grant_type(function_parameter), username(function_parameter), password(function_parameter), scope(function_parameter), client_id(function_parameter), client_secret(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scopes(function_parameter), tokenUrl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scheme_name(function_parameter), auto_error(function_parameter)。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. 敏感数据可能写入日志或错误响应

- Finding ID: `466d98830545`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `fastapi/security/oauth2.py:77`
- Scanner: rule-based-scanner

```text
print(data.client_secret)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | fastapi/security/oauth2.py:77 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：scheme_name(function_parameter), auto_error(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | fastapi/security/oauth2.py:77 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：grant_type(function_parameter), username(function_parameter), password(function_parameter), scope(function_parameter), client_id(function_parameter), client_secret(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scopes(function_parameter), tokenUrl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：scheme_name(function_parameter), auto_error(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
