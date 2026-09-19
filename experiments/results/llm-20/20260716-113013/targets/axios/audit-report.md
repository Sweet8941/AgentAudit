# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\axios-1.x`
- Source files: 151
- Languages: JavaScript(145), TypeScript(6)
- Frameworks: Express
- Dependency files: package-lock.json, package.json, test/module/cjs/package.json, test/module/esm/package.json, test/module/ts-require-default/package.json, test/module/ts-require/package.json, test/module/ts/package.json, test/module/typings/cjs/package.json, test/module/typings/esm/package.json
- Entry points: 0
- Symbols indexed: 214
- Data-flow facts: 3

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 38
- Critical / High: 3
- Priority triage: 0
- Verified / Confirmed: 0
- Rejected: 1
- Filtering statistics: `{"raw": 74, "after_filter": 39, "after_dedup": 39, "security": 38, "quality": 1, "priority": 0, "review": 3, "context": 35}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0326, "total_input_tokens": 11721, "total_output_tokens": 4420, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 2011, "output_tokens": 1393, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 3980, "output_tokens": 1687, "cost_cny": 0.0074}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 5730, "output_tokens": 1340, "cost_cny": 0.0252}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 2011, "output_tokens": 1393, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 3980, "output_tokens": 1687, "cost_cny": 0.0074}, "deepseek:judge": {"calls": 3, "input_tokens": 5730, "output_tokens": 1340, "cost_cny": 0.0252}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 1

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 0 已确认, 3 已排除, 35 待验证 (来自 2026-07-16T03:47:25). |
| recon-agent | repository_analysis | completed | 识别 151 个源码文件、9 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: node / Express; 启动命令: npm run start; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 38 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 76b30beab4ac: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | f3e0b845e4ca: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/local_command_construction_harness_with_docker_sandbox+real_service_http_reachability_plan |
| evidence-planner | iterative_verification | completed | f8a57212f05c: 2 轮迭代，覆盖率 0.67，裁决 Likely。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 2f4cfea556d6: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 6b63714ec1df: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 9930cf1f691a: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，76c8ac64b247 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0ec09e3881fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3631ff019d8b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，451e5cdcc0e7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f1330ade8894 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42da00c13db0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d6ba34eddd52 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d12629d84e6d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97ac83ad19c7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3b25d75bbe7e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5af015bbbf0b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，331a0b2b4c72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e1c71dd4757 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c2504e84479 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，73f6ae3bf550 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0d66e47f83b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ddeee50ceaf4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5db5331524e4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c016d30ffe70 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d2a4f9efc12b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb5c2094f97f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6c1cb5670974 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c16279bff819 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，219af2d43d9f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ee312f9fbe29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，edf670d30b59 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b449585545ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb3b2b6f84eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa176b37ee76 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d12d5d030ba9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85b786f26895 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42882b59caf9 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 38
- Reviewed findings: 6
- Validation artifacts: 1
- Evidence graphs: 38
- Evidence ledger entries: 101

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 20 | 0.44s | Rule scanner completed with 20 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 52 | 14.50s | Semgrep completed with 52 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\tool-execution\semgrep-execution.json |
| gitleaks | completed | 2 | 0.75s | Gitleaks completed with 2 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/notify.yml` | 51 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Review | 0.50 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/npm-tag.yml` | 28 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Rejected | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/publish.yml` | 84 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Likely | 0.67 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `.github/dependabot.yml` | 3 | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 27 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Needs Review | 0.50 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 35 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 45 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 27 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 33 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 39 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/depsreview.yaml` | 12 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/depsreview.yaml` | 16 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/notify.yml` | 35 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/notify.yml` | 43 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/npm-tag.yml` | 17 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/npm-tag.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 30 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 50 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 53 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 56 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 60 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 21 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 26 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 33 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 36 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 41 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 51 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 67 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 75 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/stale.yml` | 15 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/utils.js` | 619 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-345: Insufficient Verification of Data Authenticity | `lib/utils.js` | 689 | The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/utils.js` | 691 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-353: Missing Support for Integrity Check | `sandbox/client.html` | 5 | This tag is missing an 'integrity' subresource integrity attribute. The 'integrity' attribute allows for the browser to verify that externally hosted files (for example from a CDN) are delivered without unexpected manipulation. Without this attribute, if an attacker can modify the externally hosted resource, this could lead to XSS and other types of attacks. To prevent this, include the base64-encoded cryptographic hash of the resource (file) you’re telling the browser to fetch in the 'integrity' attribute for all externally hosted files. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `sandbox/server.js` | 14 | Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first. | Candidate | 0.33 |
| Low | context | CWE-134: Use of Externally-Controlled Format String | `sandbox/server.js` | 23 | Detected string concatenation with a non-literal variable in a util.format / console.log function. If an attacker injects a format specifier in the string, it will forge the log message. Try to use constant values for the format string. | Candidate | 0.33 |

## Finding Details

### 1. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `76b30beab4ac`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/notify.yml:51`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/notify.yml:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-96: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes code syntax before inserting the input into an executable resource, such as a library, conf |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/notify.yml:51 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-154: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special elements that could be interpreted as variable name delimiters when they are sent t |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-96: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes code syntax before inserting the input into an executable resource, such as a library, conf |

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
- Confidence: Medium
- Rationale: 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。
- Risk adjustment: 外部可控且启用 shell 时保持 High；内部常量或白名单输入可降级。

Review evidence chain:

- 发现命令执行 API 调用 `.github/workflows/notify.yml:51`。
- 命令字符串疑似包含动态拼接内容。
- 若动态内容来自外部输入，攻击者可能追加额外命令或改变参数语义。

Validation plan:

- 追踪命令参数来源，确认是否来自请求参数、表单、配置文件或 CLI。
- 在本地沙箱使用 harmless payload，例如追加 `echo audit_test`，验证是否会改变命令行为。
- 改用参数数组调用并关闭 shell 后，再确认 payload 不再改变命令行语义。

Possible false-positive conditions:

- 如果参数经过严格白名单校验，或命令 API 未启用 shell，风险可能降低。

### 2. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `f3e0b845e4ca`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/npm-tag.yml:28`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/npm-tag.yml:28 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | The command `npm dist-tag add axios@${{ github.event.inputs.version }} ${{ github.event.inputs.tag }}` is not vulnerable to shell injection because npm is a Node.js program that does not invoke a shell to parse its arguments. The ${{ }} interpolation is performed by GitHub Actions before the command is executed, but the resulting string is passed as arguments to npm, which treats them as data, not code. Even if the inputs contain shell metacharacters, they will not be executed. Additionally, npm validates the version and tag formats, rejecting invalid inputs. Therefore, no command injection is possible. |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/npm-tag.yml:28 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | The command `npm dist-tag add axios@${{ github.event.inputs.version }} ${{ github.event.inputs.tag }}` is not vulnerable to shell injection because npm is a Node.js program that does not invoke a shell to parse its arguments. The ${{ }} interpolation is performed by GitHub Actions before the command is executed, but the resulting string is passed as arguments to npm, which treats them as data, not code. Even if the inputs contain shell metacharacters, they will not be executed. Additionally, npm validates the version and tag formats, rejecting invalid inputs. Therefore, no command injection is possible. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Rejected
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: The command `npm dist-tag add axios@${{ github.event.inputs.version }} ${{ github.event.inputs.tag }}` is not vulnerable to shell injection because npm is a Node.js program that does not invoke a shell to parse its arguments. The ${{ }} interpolation is performed by GitHub Actions before the command is executed, but the resulting string is passed as arguments to npm, which treats them as data, not code. Even if the inputs contain shell metacharacters, they will not be executed. Additionally, npm validates the version and tag formats, rejecting invalid inputs. Therefore, no command injection is possible.
- Risk adjustment: None. This is a false positive with no security impact.

Review evidence chain:

- 第一轮判断: 在 GitHub Actions 的 run 步骤中直接使用了 ${{ github.event.inputs.version }} 和 ${{ github.event.inputs.tag }} 进行变量插值。这两个值来源于 workflow_dispatch 事件的外部用户输入，未经任何过滤或通过 env 中转变量处理，攻击者可以通过构造恶意输入（如包含分号或反引号的字符串）实现操作系统命令注入。
- 第二轮质疑: 第一轮结论认为存在命令注入，但实际分析表明该漏洞不可利用。npm dist-tag add 命令的参数由 npm 内部解析，不会传递给 shell 执行命令注入。此外，GitHub Actions 的 run 步骤中，${{ }} 插值在 shell 解析之前已完成，且 npm 会验证 version 和 tag 格式，不符合规范的输入会被拒绝。因此，不存在命令注入风险。
- The run step executes `npm dist-tag add` with interpolated inputs.
- npm is a Node.js application that does not spawn a shell to interpret its arguments; it processes them internally.
- GitHub Actions ${{ }} interpolation happens before the command is constructed, but the resulting string is passed to npm as arguments, not to a shell.
- npm performs validation on version (semver) and tag (alphanumeric) formats, rejecting inputs that do not conform.
- No shell is involved in the execution of npm, so shell metacharacters like ; or backticks are not interpreted.

Validation plan:

- In a test environment, run `npm dist-tag add axios@'test; echo VULN' testtag` and observe that no echo command is executed; npm should report an error about invalid version.
- Review npm source code or documentation to confirm that dist-tag add does not execute shell commands with its arguments.

Possible false-positive conditions:

- 第一轮结论误将 npm 命令的参数注入等同于 shell 命令注入，忽略了 npm 内部对参数的处理逻辑
- GitHub Actions 的 run 步骤中，如果命令本身不调用 shell（如 npm 是 Node.js 程序），则注入不成立
- 即使输入包含反引号或分号，npm 也会将其作为普通字符串传递给 dist-tag add 的参数，不会执行
- The initial finding incorrectly assumed that npm commands are executed in a shell context where metacharacters are interpreted.
- The risk is non-existent because the command is not passed to a shell; it is directly executed by the Node.js runtime.

### 3. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `f8a57212f05c`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/publish.yml:84`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Likely
- Coverage: 0.67
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Supported | multi-agent-llm-review-agent:fallback | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | multi-agent-llm-review-agent:fallback | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator+runtime-validation-planner | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 Generated Docker runtime artifacts and a real-service HTTP reachability plan. Use --runtime-execute to build the image, start the service, run probes, and collect evidence. |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:84 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| multi-agent-llm-review-agent:fallback | propagation | Supported | medium | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| multi-agent-llm-review-agent:fallback | missing_guard | Supported | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator+runtime-validation-planner | verification | Unknown | high | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 Generated Docker runtime artifacts and a real-service HTTP reachability plan. Use --runtime-execute to build the image, start the service, run probes, and collect evidence. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.67 | 0.3400 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | safe_validation | verification | low | 0.67 → 0.67 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:fallback
- Verdict: likely_true_positive
- Confidence: High
- Rationale: 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string.
- Risk adjustment: 维持 High。由于存在 GITHUB_TOKEN 泄露风险且用户输入直接注入到 shell 中，一旦利用成功影响极大，符合 OS Command Injection 的高危定义。

Review evidence chain:

- 第84行在 run: 脚本中直接使用了不安全的变量插值 ${{ github.event.inputs.tag || github.event.release.tag_name }}
- github.event.inputs.tag 是用户可控的输入源，可包含恶意的 shell 元字符
- 该步骤同时暴露了 GITHUB_TOKEN 环境变量，一旦命令注入成功，攻击者可利用该 token 提升权限或窃取仓库机密

Validation plan:

- 在测试仓库中手动触发该工作流，在 tag 输入框中填入包含无害 shell 命令的测试载荷，例如 'v1.0.0; echo INJECTION_SUCCESS #'，检查工作流运行日志中是否出现 INJECTION_SUCCESS 输出
- 检查 ./bin/actions/notify_published.js 脚本的参数解析逻辑，确认其是否对传入的 --tag 参数进行二次执行或存在其他命令注入放大风险

Possible false-positive conditions:

- 如果该工作流仅由高度受信的内部人员通过 release 事件触发，且 workflow_dispatch 的 inputs.tag 未被启用或受到严格的分支/环境保护规则限制，则实际被利用的可能性较低
- 如果 Node.js 脚本内部对参数进行了严格的白名单校验并立即退出，注入的 shell 命令虽然会在脚本执行前由 shell 运行，但可能不会产生严重后果

Automatic validation artifact:

- Status: prepared
- Type: local_command_construction_harness_with_docker_sandbox+real_service_http_reachability_plan
- Safety level: dry_run_no_execution
- Summary: 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 Generated Docker runtime artifacts and a real-service HTTP reachability plan. Use --runtime-execute to build the image, start the service, run probes, and collect evidence.

Validation steps:

- 阅读生成脚本，确认它不会执行 shell 命令。
- 运行脚本查看 unsafe command string 如何吸收 payload。
- 将目标代码改为参数数组调用，并避免 shell=True 或 shell 拼接。
- Confirm Docker Desktop is running.
- Build and run the generated runtime image.
- Wait until http://127.0.0.1:3000 accepts TCP connections.
- Send harmless HTTP probes to candidate business endpoints and record status, body preview, and logs.

Validation evidence:

- 候选命令执行点位于 `.github/workflows/publish.yml:84`。
- 验证脚本使用 harmless payload，并明确不执行构造出的命令。
- Docker 沙箱默认不挂载目标仓库，降低验证误操作风险。
- Runtime: node / Express
- Startup command: npm run start
- Candidate endpoints: GET /

Safe payloads:

- `127.0.0.1 && echo audit_test`
- `GET / :: ?host=127.0.0.1`

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/axios/validation/f8a57212f05c_command_validation.py`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/axios/validation/f8a57212f05c.Dockerfile`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/axios/validation/f8a57212f05c_run_docker.ps1`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\runtime\runtime-profile.json`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\runtime\Dockerfile.agentaudit`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\runtime\docker-compose.agentaudit.yml`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\runtime\run_runtime.ps1`
- `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\runtime\probe_runtime.py`

Limitations:

- 脚本不执行目标项目代码，因此不能单独证明业务路径可达。
- This plan is non-destructive and uses harmless payloads.
- Projects that need databases, queues, migrations, or third-party secrets may need compose edits first.

### 4. This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown

- Finding ID: `2f4cfea556d6`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `.github/dependabot.yml:3`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/dependabot.yml:3 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-36: r they have been checked. Use an application firewall that can detect attacks against this weakness. It can be beneficial in cases in which the code cannot be fixed (because it is controlled by a thir |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/dependabot.yml:3 |
| semgrep | risky_sink | Supported | low | Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-1351: A hardware device, or the firmware running on it, is                 missing or has incorrect protection features to maintain                 goals of security primitives when the device is cooled bel |
| knowledge-base-agent | missing_guard | Supported | low | CWE-521: on requires a 			   password to be changed within a fixed time window (such 			   as every 90 days). However, this approach has 			   significant limitations in the current threat 			   landscape, and |
| knowledge-base-agent | missing_guard | Supported | low | CWE-36: r they have been checked. Use an application firewall that can detect attacks against this weakness. It can be beneficial in cases in which the code cannot be fixed (because it is controlled by a thir |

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

- 扫描器 `semgrep` 在 `.github/dependabot.yml:3` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6b63714ec1df`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:22`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:22 |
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

- 扫描器 `semgrep` 在 `.github/workflows/ci.yml:22` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9930cf1f691a`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:27`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-71: This entry has been deprecated as it represents a specific observed example of a UNIX Hard Link weakness type rather than its own individual weakness type. Please refer to CWE-62. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:27 |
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

- 扫描器 `semgrep` 在 `.github/workflows/ci.yml:27` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 7. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `76c8ac64b247`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:35`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:35 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 8. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0ec09e3881fb`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:45`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:45 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ci.yml:45 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3631ff019d8b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:27`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:27 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `451e5cdcc0e7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:33`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:33 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `f1330ade8894`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:39`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:39 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:39 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `42da00c13db0`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/depsreview.yaml:12`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/depsreview.yaml:12 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/depsreview.yaml:12 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d6ba34eddd52`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/depsreview.yaml:16`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/depsreview.yaml:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/depsreview.yaml:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d12629d84e6d`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/notify.yml:35`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/notify.yml:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/notify.yml:35 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `97ac83ad19c7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/notify.yml:43`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/notify.yml:43 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/notify.yml:43 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3b25d75bbe7e`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/npm-tag.yml:17`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/npm-tag.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/npm-tag.yml:17 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5af015bbbf0b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/npm-tag.yml:22`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/npm-tag.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/npm-tag.yml:22 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `331a0b2b4c72`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:22`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/pr.yml:22 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9e1c71dd4757`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:30`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:30 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/pr.yml:30 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `7c2504e84479`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:50`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/pr.yml:50 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `73f6ae3bf550`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:53`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:53 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/pr.yml:53 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0d66e47f83b7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:56`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:56 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/pr.yml:56 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ddeee50ceaf4`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:60`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:60 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/pr.yml:60 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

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

### 25. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c016d30ffe70`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:26`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:26 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d2a4f9efc12b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:33`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:33 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `eb5c2094f97f`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:36`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:36 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6c1cb5670974`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:41`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:41 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c16279bff819`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:51`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:51 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `219af2d43d9f`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:67`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:67 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ee312f9fbe29`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:75`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:75 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/publish.yml:75 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `edf670d30b59`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/stale.yml:15`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/stale.yml:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/stale.yml:15 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. 安全场景使用不安全随机数生成器

- Finding ID: `b449585545ef`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/utils.js:619`
- Scanner: rule-based-scanner

```text
str += alphabet[Math.random() * length|0]
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/utils.js:619 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/utils.js:619 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message.

- Finding ID: `fb3b2b6f84eb`
- Category: CWE-345: Insufficient Verification of Data Authenticity
- Severity: Medium
- Confidence: Medium
- Location: `lib/utils.js:689`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/utils.js:689 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/utils.js:689 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. 安全场景使用不安全随机数生成器

- Finding ID: `aa176b37ee76`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/utils.js:691`
- Scanner: rule-based-scanner

```text
})(`axios@${Math.random()}`, []) : (cb) => setTimeout(cb);
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/utils.js:691 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/utils.js:691 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. This tag is missing an 'integrity' subresource integrity attribute. The 'integrity' attribute allows for the browser to verify that externally hosted files (for example from a CDN) are delivered without unexpected manipulation. Without this attribute, if an attacker can modify the externally hosted resource, this could lead to XSS and other types of attacks. To prevent this, include the base64-encoded cryptographic hash of the resource (file) you’re telling the browser to fetch in the 'integrity' attribute for all externally hosted files.

- Finding ID: `d12d5d030ba9`
- Category: CWE-353: Missing Support for Integrity Check
- Severity: Medium
- Confidence: Medium
- Location: `sandbox/client.html:5`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | sandbox/client.html:5 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | sandbox/client.html:5 |
| semgrep | risky_sink | Supported | low | Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first.

- Finding ID: `85b786f26895`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `sandbox/server.js:14`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | sandbox/server.js:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | sandbox/server.js:14 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. Detected string concatenation with a non-literal variable in a util.format / console.log function. If an attacker injects a format specifier in the string, it will forge the log message. Try to use constant values for the format string.

- Finding ID: `42882b59caf9`
- Category: CWE-134: Use of Externally-Controlled Format String
- Severity: Low
- Confidence: Medium
- Location: `sandbox/server.js:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.audit.unsafe-formatstring.unsafe-formatstring` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | sandbox/server.js:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.unsafe-formatstring.unsafe-formatstring` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | sandbox/server.js:23 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.audit.unsafe-formatstring.unsafe-formatstring` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
