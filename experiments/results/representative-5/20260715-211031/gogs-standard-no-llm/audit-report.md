# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\gogs-main`
- Source files: 532
- Languages: Go(302), JavaScript(171), SQL(1), Shell(5), TypeScript(53)
- Frameworks: None detected
- Dependency files: go.mod, go.sum, package.json, pnpm-lock.yaml, web/package.json
- Entry points: 0
- Symbols indexed: 500
- Data-flow facts: 0

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 57
- Critical / High: 19
- Priority triage: 0
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{"raw": 408, "after_filter": 71, "after_dedup": 60, "security": 57, "quality": 3, "priority": 0, "review": 20, "context": 37}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | skipped | 未检索到该项目的审计历史记忆。 |
| recon-agent | repository_analysis | completed | 识别 532 个源码文件、5 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: go / Gogs/Gitea; 启动命令: go run ./cmd/gogs web; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 57 个候选风险。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 679c4a32b311: 1 轮迭代，覆盖率 0.40，裁决 Candidate。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 29b2927f82cb: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 0e5c29ffe21c: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 7771984c6e65: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | ef2347c68618: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 50b0af572775: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 9fe905e39f4c: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 0c9ab9cf87ec: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | ab7a15da06d3: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 47f5a484b7ed: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | b16106f6b877: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | bdb8565f30a2: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | e66fb4c5db96: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | d5310b5403ed: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 16bb832dae9c: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | f7732fcc6402: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | cb083f08fc65: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 521fe80084b7: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 98197b67a1a9: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 47e730a9447c: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | bf25b978633e: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 25e56f995b1a: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 5d49f9776e8b: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 2b31e65f4d42: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 41882b1b7de5: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 687ea1999ea7: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 4c4a2632e729: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 65d111897e04: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 76f355d2ddc3: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 22bde7b037aa: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | e17b5b01d476: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | d3015cc1966e: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 0b255fd988e1: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 378b8d615ada: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 7b0928237b3b: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 5304df52d6b0: 1 轮迭代，覆盖率 0.33，裁决 Candidate。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b65370fdcb73 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c1dc632bb130 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ec3ab1f875c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，da17e32659cb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b336c4035244 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3a7f0391227c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0f7a9e877413 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，38451416d1e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2557c37e47df 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8734d5807cf5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0909b04c71e7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41ad6aca2bda 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7572aac19a0a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5616ac9f833c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，486e2f46d25f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9ddd86899bf6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7f38e14bbe78 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9d0763427d02 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0547eb801091 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e4a7a2c4c686 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，885ac4ca9a7d 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 57
- Reviewed findings: 32
- Validation artifacts: 3
- Evidence graphs: 57
- Evidence ledger entries: 277

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 127 | 6.15s | Rule scanner completed with 127 finding(s). | experiments\results\representative-5\20260715-211031\gogs-standard-no-llm\tool-execution\rule-based-scanner-execution.json |
| gosec | skipped | 0 | 0.06s | gosec is not installed or not on PATH. | experiments\results\representative-5\20260715-211031\gogs-standard-no-llm\tool-execution\gosec-execution.json |
| semgrep | completed | 281 | 79.87s | Semgrep completed with 281 finding(s). | experiments\results\representative-5\20260715-211031\gogs-standard-no-llm\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 1.39s | Gitleaks completed with 0 finding(s). | experiments\results\representative-5\20260715-211031\gogs-standard-no-llm\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Medium | review | Weak Cryptography | `internal/cryptox/sha.go` | 10 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/release.yml` | 63 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Review | 0.50 |
| High | review | CWE-269: Improper Privilege Management | `Dockerfile` | 55 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Review | 0.50 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `Dockerfile` | 56 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/gogs/hook.go` | 144 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/gogs/hook.go` | 178 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/gogs/hook.go` | 263 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/gogs/serv.go` | 251 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/gogs/serv.go` | 253 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/dbtest/dbtest.go` | 46 | Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/dbtest/dbtest.go` | 49 | Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/dbtest/dbtest.go` | 60 | Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/dbtest/dbtest.go` | 82 | Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/dbtest/dbtest.go` | 85 | Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/dbtest/dbtest.go` | 96 | Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `internal/process/manager.go` | 89 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `internal/ssh/ssh.go` | 63 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `internal/testx/exec.go` | 18 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | Authentication Bypass | `web/src/pages/user/SignIn.tsx` | 85 | 硬编码认证凭据或弱比较 | Needs Verification | 0.40 |
| High | review | Authentication Bypass | `web/src/pages/user/SignUp.tsx` | 98 | 硬编码认证凭据或弱比较 | Needs Verification | 0.40 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `cmd/gogs/internal/web/webapp_prod.go` | 65 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `internal/database/backup.go` | 224 | String-formatted SQL query detected. This could lead to SQL injection if the string is not sanitized properly. Audit this call to ensure the SQL is not manipulable by external data. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/email/email.go` | 61 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/gitx/diff.go` | 32 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/gitx/diff.go` | 105 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-665: Improper Initialization | `internal/route/api/v1/repo_repo.go` | 171 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Needs Review | 0.50 |
| Medium | context | CWE-665: Improper Initialization | `internal/route/api/v1/repo_repo.go` | 281 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/route/repo/view.go` | 180 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/route/repo/view.go` | 186 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/route/user/setting.go` | 494 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/template/template.go` | 138 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/template/template.go` | 142 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `internal/tool/tool.go` | 297 | Found a formatted template string passed to 'template.HTML()'. 'template.HTML()' does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. | Needs Review | 0.50 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `pnpm-workspace.yaml` | 1 | Missing or incorrect blockExoticSubdeps. Set `blockExoticSubdeps: true` to transitive dependencies from being installed from untrusted sources. Added in: v10.26.0 Reference: https://pnpm.io/settings#blockexoticsubdeps | Needs Review | 0.50 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `templates/repo/diff/page.tmpl` | 19 | Detected template variable interpolation in an HTML tag. This is potentially vulnerable to cross-site scripting (XSS) attacks because a malicious actor has control over HTML but without the need to use escaped characters. Use explicit tags instead. | Needs Review | 0.50 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `cmd/gogs/hook.go` | 241 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `cmd/gogs/internal/web/cache.go` | 80 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `cmd/gogs/internal/web/web.go` | 620 | Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `internal/auth/github/config.go` | 27 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `internal/auth/ldap/config.go` | 156 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `internal/auth/smtp/config.go` | 49 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) | `internal/avatar/avatar.go` | 6 | Do not use `math/rand`. Use `crypto/rand` instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `internal/cryptox/md5.go` | 4 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/cryptox/md5.go` | 9 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `internal/cryptox/md5.go` | 15 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `internal/cryptox/sha.go` | 4 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/database/access_tokens.go` | 83 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/database/repo_editor.go` | 71 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/database/users.go` | 325 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `internal/database/webhook.go` | 715 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `internal/email/message.go` | 87 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `internal/route/repo/tasks.go` | 38 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/route/user/setting.go` | 125 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/template/template.go` | 151 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `internal/tool/tool.go` | 4 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `internal/tool/tool.go` | 113 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `internal/tool/tool.go` | 124 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |

## Finding Details

### 1. 使用弱加密算法或不安全哈希

- Finding ID: `679c4a32b311`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `internal/cryptox/sha.go:10`
- Scanner: multi-scanner

```text
func SHA1(str string) string {
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/cryptox/sha.go:10 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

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

- 候选风险位于 `internal/cryptox/sha.go:10`。

Generated artifacts:

- `experiments/results/representative-5/20260715-211031/gogs-standard-no-llm/validation/679c4a32b311_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 2. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `29b2927f82cb`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/release.yml:63`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/release.yml:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-96: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes code syntax before inserting the input into an executable resource, such as a library, conf |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。
- Risk adjustment: 外部可控且启用 shell 时保持 High；内部常量或白名单输入可降级。

Review evidence chain:

- 发现命令执行 API 调用 `.github/workflows/release.yml:63`。
- 命令字符串疑似包含动态拼接内容。
- 若动态内容来自外部输入，攻击者可能追加额外命令或改变参数语义。

Validation plan:

- 追踪命令参数来源，确认是否来自请求参数、表单、配置文件或 CLI。
- 在本地沙箱使用 harmless payload，例如追加 `echo audit_test`，验证是否会改变命令行为。
- 改用参数数组调用并关闭 shell 后，再确认 payload 不再改变命令行语义。

Possible false-positive conditions:

- 如果参数经过严格白名单校验，或命令 API 未启用 shell，风险可能降低。

### 3. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `0e5c29ffe21c`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `Dockerfile:55`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | Dockerfile:55 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-272: The elevated privilege level required to perform operations such as chroot() should be dropped immediately after the operation is performed.  Mitigations: Very carefully manage the setting, management |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `Dockerfile:55` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 4. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `7771984c6e65`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `Dockerfile:56`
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
| 定位到具体文件与代码行 | Supported | semgrep | Dockerfile:56 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-120: your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `Dockerfile:56` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `ef2347c68618`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/gogs/hook.go:144`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/hook.go:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `cmd/gogs/hook.go:144` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `50b0af572775`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/gogs/hook.go:178`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/hook.go:178 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `cmd/gogs/hook.go:178` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 7. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `9fe905e39f4c`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/gogs/hook.go:263`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/hook.go:263 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `cmd/gogs/hook.go:263` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 8. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `0c9ab9cf87ec`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/gogs/serv.go:251`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/serv.go:251 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `cmd/gogs/serv.go:251` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 9. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `ab7a15da06d3`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/gogs/serv.go:253`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/serv.go:253 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `cmd/gogs/serv.go:253` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 10. Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls.

- Finding ID: `47f5a484b7ed`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/dbtest/dbtest.go:46`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/dbtest/dbtest.go:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/dbtest/dbtest.go:46`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 11. Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls.

- Finding ID: `b16106f6b877`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/dbtest/dbtest.go:49`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/dbtest/dbtest.go:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/dbtest/dbtest.go:49`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 12. Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls.

- Finding ID: `bdb8565f30a2`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/dbtest/dbtest.go:60`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/dbtest/dbtest.go:60 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/dbtest/dbtest.go:60`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 13. Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls.

- Finding ID: `e66fb4c5db96`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/dbtest/dbtest.go:82`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/dbtest/dbtest.go:82 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/dbtest/dbtest.go:82`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 14. Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls.

- Finding ID: `d5310b5403ed`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/dbtest/dbtest.go:85`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/dbtest/dbtest.go:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/dbtest/dbtest.go:85`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 15. Detected string concatenation with a non-literal variable in a "database/sql" Go SQL statement. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. You can use prepared statements with the 'Prepare' and 'PrepareContext' calls.

- Finding ID: `16bb832dae9c`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/dbtest/dbtest.go:96`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/dbtest/dbtest.go:96 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.sqli.gosql-sqli.gosql-sqli` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/dbtest/dbtest.go:96`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 16. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `f7732fcc6402`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/process/manager.go:89`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/process/manager.go:89 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/process/manager.go:89` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 17. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `cb083f08fc65`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/ssh/ssh.go:63`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/ssh/ssh.go:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/ssh/ssh.go:63` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 18. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `521fe80084b7`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `internal/testx/exec.go:18`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/testx/exec.go:18 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/testx/exec.go:18` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 19. 硬编码认证凭据或弱比较

- Finding ID: `98197b67a1a9`
- Category: Authentication Bypass
- Severity: High
- Confidence: Medium
- Location: `web/src/pages/user/SignIn.tsx:85`
- Scanner: rule-based-scanner

```text
else if (focusField === "password") passwordRef.current?.focus();
```

Scanner evidence: 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。

Recommendation: 凭据必须从安全存储读取，使用常量时间比较函数防止时序攻击。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 操作需要已认证身份; 存在绕过认证的路径或方法; 验证认证绕过是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | web/src/pages/user/SignIn.tsx:85 |
| 认证逻辑存在缺陷 | Supported | rule-based-scanner | 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。 |
| 操作需要已认证身份 | Unknown | - | - |
| 存在绕过认证的路径或方法 | Unknown | - | - |
| 验证认证绕过是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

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

- 候选风险位于 `web/src/pages/user/SignIn.tsx:85`。

Generated artifacts:

- `experiments/results/representative-5/20260715-211031/gogs-standard-no-llm/validation/98197b67a1a9_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 20. 硬编码认证凭据或弱比较

- Finding ID: `47e730a9447c`
- Category: Authentication Bypass
- Severity: High
- Confidence: Medium
- Location: `web/src/pages/user/SignUp.tsx:98`
- Scanner: rule-based-scanner

```text
else if (focusField === "password") passwordRef.current?.focus();
```

Scanner evidence: 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。

Recommendation: 凭据必须从安全存储读取，使用常量时间比较函数防止时序攻击。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 操作需要已认证身份; 存在绕过认证的路径或方法; 验证认证绕过是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | web/src/pages/user/SignUp.tsx:98 |
| 认证逻辑存在缺陷 | Supported | rule-based-scanner | 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。 |
| 操作需要已认证身份 | Unknown | - | - |
| 存在绕过认证的路径或方法 | Unknown | - | - |
| 验证认证绕过是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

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

- 候选风险位于 `web/src/pages/user/SignUp.tsx:98`。

Generated artifacts:

- `experiments/results/representative-5/20260715-211031/gogs-standard-no-llm/validation/47e730a9447c_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 21. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `bf25b978633e`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/gogs/internal/web/webapp_prod.go:65`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/internal/web/webapp_prod.go:65 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-80: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters such as "<", ">", and "&" that could be interpreted as web-scripting ele |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `cmd/gogs/internal/web/webapp_prod.go:65` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 22. String-formatted SQL query detected. This could lead to SQL injection if the string is not sanitized properly. Audit this call to ensure the SQL is not manipulable by external data.

- Finding ID: `25e56f995b1a`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `internal/database/backup.go:224`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/database/backup.go:224 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.database.string-formatted-query.string-formatted-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2019-12423: SQL injection vulnerability in Apache JSPWiki allows attackers to execute arbitrary SQL commands via the search functionality. Fixed in: 2.11.0 Affected: Apache JSPWiki |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: SQL 调用附近存在字符串插值或拼接迹象，关键是确认变量是否来自外部输入。
- Risk adjustment: 确认外部可控后保持 High，否则降为 Medium 或记录为待确认。

Review evidence chain:

- 发现 SQL 执行点 `internal/database/backup.go:224`。
- 查询语句疑似由字符串插值、拼接或格式化生成。
- 若拼接变量可由外部请求控制，则存在注入风险。

Validation plan:

- 追踪 SQL 参数变量来源，确认是否来自 HTTP 请求、CLI 参数或文件输入。
- 构造包含引号和布尔条件的无害测试输入，观察 SQL 语义是否被改变。
- 改为参数化查询后重新扫描，确认风险消失。

Possible false-positive conditions:

- 如果变量来自固定枚举、强类型 ORM 或可信内部常量，可能是误报。

### 23. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `5d49f9776e8b`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/email/email.go:61`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/email/email.go:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/email/email.go:61` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 24. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `2b31e65f4d42`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/gitx/diff.go:32`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/gitx/diff.go:32 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/gitx/diff.go:32` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 25. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `41882b1b7de5`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/gitx/diff.go:105`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/gitx/diff.go:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/gitx/diff.go:105` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 26. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `687ea1999ea7`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/api/v1/repo_repo.go:171`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/route/api/v1/repo_repo.go:171 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-458: This weakness has been deprecated because its name and description did not match. The description duplicated CWE-454, while the name suggested a more abstract initialization problem. Please refer to C |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/route/api/v1/repo_repo.go:171` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 27. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `4c4a2632e729`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/api/v1/repo_repo.go:281`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/route/api/v1/repo_repo.go:281 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-458: This weakness has been deprecated because its name and description did not match. The description duplicated CWE-454, while the name suggested a more abstract initialization problem. Please refer to C |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/route/api/v1/repo_repo.go:281` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 28. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `65d111897e04`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/repo/view.go:180`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/route/repo/view.go:180 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/route/repo/view.go:180` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 29. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `76f355d2ddc3`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/repo/view.go:186`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/route/repo/view.go:186 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/route/repo/view.go:186` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 30. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `22bde7b037aa`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/user/setting.go:494`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.net.unescaped-data-in-url.unescaped-data-in-url` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/route/user/setting.go:494 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.unescaped-data-in-url.unescaped-data-in-url` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `multi-scanner` 在 `internal/route/user/setting.go:494` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 31. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `e17b5b01d476`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/template/template.go:138`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/template/template.go:138 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/template/template.go:138` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 32. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `d3015cc1966e`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/template/template.go:142`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/template/template.go:142 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `internal/template/template.go:142` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 33. Found a formatted template string passed to 'template.HTML()'. 'template.HTML()' does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability.

- Finding ID: `0b255fd988e1`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `internal/tool/tool.go:297`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | internal/tool/tool.go:297 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-81: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters that could be interpreted as web-scripting elements when they are sent t |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `multi-scanner` 在 `internal/tool/tool.go:297` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 34. Missing or incorrect blockExoticSubdeps. Set `blockExoticSubdeps: true` to transitive dependencies from being installed from untrusted sources. Added in: v10.26.0 Reference: https://pnpm.io/settings#blockexoticsubdeps

- Finding ID: `378b8d615ada`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `pnpm-workspace.yaml:1`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `package_managers.pnpm.pnpm-block-exotic-sub-dependencies.pnpm-block-exotic-sub-dependencies` matched this code location. | semgrep: Semgrep rule `package_managers.pnpm.pnpm-trust-policy.pnpm-trust-policy` matched this code location. | semgrep: Semgrep rule `package_managers.pnpm.pnpm-missing-minimum-release-age.pnpm-minimum-release-age` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | pnpm-workspace.yaml:1 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `package_managers.pnpm.pnpm-block-exotic-sub-dependencies.pnpm-block-exotic-sub-dependencies` matched this code location. \| semgrep: Semgrep rule `package_managers.pnpm.pnpm-trust-policy.pnpm-trust-policy` matched this code location. \| semgrep: Semgrep rule `package_managers.pnpm.pnpm-missing-minimum-release-age.pnpm-minimum-release-age` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-217: This entry has been deprecated because it incorporated and confused multiple weaknesses. The issues formerly covered in this entry can be found at CWE-766 and CWE-767. |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `multi-scanner` 在 `pnpm-workspace.yaml:1` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 35. Detected template variable interpolation in an HTML tag. This is potentially vulnerable to cross-site scripting (XSS) attacks because a malicious actor has control over HTML but without the need to use escaped characters. Use explicit tags instead.

- Finding ID: `7b0928237b3b`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `templates/repo/diff/page.tmpl:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-interpolation-in-tag.no-interpolation-in-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | templates/repo/diff/page.tmpl:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-interpolation-in-tag.no-interpolation-in-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-80: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes special characters such as "<", ">", and "&" that could be interpreted as web-scripting ele |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `semgrep` 在 `templates/repo/diff/page.tmpl:19` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 36. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `5304df52d6b0`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `cmd/gogs/hook.go:241`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/hook.go:241 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 37. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `b65370fdcb73`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `cmd/gogs/internal/web/cache.go:80`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/internal/web/cache.go:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 38. Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information.

- Finding ID: `c1dc632bb130`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `cmd/gogs/internal/web/web.go:620`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/gogs/internal/web/web.go:620 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 39. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `ec3ab1f875c4`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `internal/auth/github/config.go:27`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/auth/github/config.go:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 40. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `da17e32659cb`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `internal/auth/ldap/config.go:156`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/auth/ldap/config.go:156 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 41. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `b336c4035244`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `internal/auth/smtp/config.go:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/auth/smtp/config.go:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 42. Do not use `math/rand`. Use `crypto/rand` instead.

- Finding ID: `3a7f0391227c`
- Category: CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- Severity: Medium
- Confidence: Medium
- Location: `internal/avatar/avatar.go:6`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/avatar/avatar.go:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.math_random.math-random-used` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 43. 使用弱加密算法或不安全哈希

- Finding ID: `0f7a9e877413`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/cryptox/md5.go:4`
- Scanner: rule-based-scanner

```text
"crypto/md5"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/cryptox/md5.go:4 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 44. 使用弱加密算法或不安全哈希

- Finding ID: `38451416d1e3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/cryptox/md5.go:9`
- Scanner: rule-based-scanner

```text
func MD5(str string) string {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/cryptox/md5.go:9 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 45. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `2557c37e47df`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `internal/cryptox/md5.go:15`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/cryptox/md5.go:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 46. 使用弱加密算法或不安全哈希

- Finding ID: `8734d5807cf5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/cryptox/sha.go:4`
- Scanner: rule-based-scanner

```text
"crypto/sha1"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/cryptox/sha.go:4 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 47. 使用弱加密算法或不安全哈希

- Finding ID: `0909b04c71e7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/database/access_tokens.go:83`
- Scanner: rule-based-scanner

```text
token := cryptox.SHA1(uuid.New().String())
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/database/access_tokens.go:83 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 48. 使用弱加密算法或不安全哈希

- Finding ID: `41ad6aca2bda`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/database/repo_editor.go:71`
- Scanner: rule-based-scanner

```text
EnvRepoOwnerSaltMd5 + "=" + cryptox.MD5(opts.OwnerSalt),
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/database/repo_editor.go:71 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 49. 使用弱加密算法或不安全哈希

- Finding ID: `7572aac19a0a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/database/users.go:325`
- Scanner: rule-based-scanner

```text
Avatar:          cryptox.MD5(email), // Gravatar URL uses the MD5 hash of the email, see https://en.gravatar.com/site/implement/hash/
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/database/users.go:325 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 50. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `5616ac9f833c`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `internal/database/webhook.go:715`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/database/webhook.go:715 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 51. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `486e2f46d25f`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `internal/email/message.go:87`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/email/message.go:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 52. 使用弱加密算法或不安全哈希

- Finding ID: `9ddd86899bf6`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/repo/tasks.go:38`
- Scanner: rule-based-scanner

```text
if secret != cryptox.MD5(owner.Salt) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/route/repo/tasks.go:38 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 53. 使用弱加密算法或不安全哈希

- Finding ID: `7f38e14bbe78`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/route/user/setting.go:125`
- Scanner: rule-based-scanner

```text
avatar := cryptox.MD5(f.Gravatar)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/route/user/setting.go:125 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 54. 使用弱加密算法或不安全哈希

- Finding ID: `9d0763427d02`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/template/template.go:151`
- Scanner: rule-based-scanner

```text
return cryptox.SHA1(str)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/template/template.go:151 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 55. 使用弱加密算法或不安全哈希

- Finding ID: `0547eb801091`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/tool/tool.go:4`
- Scanner: rule-based-scanner

```text
"crypto/sha1"
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/tool/tool.go:4 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 56. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `e4a7a2c4c686`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `internal/tool/tool.go:113`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | internal/tool/tool.go:113 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 57. 使用弱加密算法或不安全哈希

- Finding ID: `885ac4ca9a7d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `internal/tool/tool.go:124`
- Scanner: rule-based-scanner

```text
return cryptox.MD5(strings.ToLower(strings.TrimSpace(email)))
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | internal/tool/tool.go:124 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |
