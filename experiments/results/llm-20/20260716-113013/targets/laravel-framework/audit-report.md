# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\framework-13.x`
- Source files: 1449
- Languages: JavaScript(1), PHP(1444), SQL(1), Shell(3)
- Frameworks: Express, Laravel
- Dependency files: composer.json, src/Illuminate/Auth/composer.json, src/Illuminate/Broadcasting/composer.json, src/Illuminate/Bus/composer.json, src/Illuminate/Cache/composer.json, src/Illuminate/Collections/composer.json, src/Illuminate/Config/composer.json, src/Illuminate/Console/composer.json, src/Illuminate/Container/composer.json, src/Illuminate/Contracts/composer.json, src/Illuminate/Cookie/composer.json, src/Illuminate/Database/composer.json, src/Illuminate/Encryption/composer.json, src/Illuminate/Events/composer.json, src/Illuminate/Filesystem/composer.json, src/Illuminate/Hashing/composer.json, src/Illuminate/Http/composer.json, src/Illuminate/Log/composer.json, src/Illuminate/Macroable/composer.json, src/Illuminate/Mail/composer.json, src/Illuminate/Notifications/composer.json, src/Illuminate/Pagination/composer.json, src/Illuminate/Pipeline/composer.json, src/Illuminate/Queue/composer.json, src/Illuminate/Redis/composer.json, src/Illuminate/Routing/composer.json, src/Illuminate/Session/composer.json, src/Illuminate/Support/composer.json, src/Illuminate/Testing/composer.json, src/Illuminate/Translation/composer.json, src/Illuminate/Validation/composer.json, src/Illuminate/View/composer.json
- Entry points: 0
- Symbols indexed: 500
- Data-flow facts: 0

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 93
- Critical / High: 54
- Priority triage: 16
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{"raw": 207, "after_filter": 112, "after_dedup": 93, "security": 93, "quality": 0, "priority": 16, "review": 38, "context": 39}`
- LLM budget record: `{"total_calls": 27, "total_cost_cny": 0.0875, "total_input_tokens": 29670, "total_output_tokens": 12917, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 9, "input_tokens": 5776, "output_tokens": 3853, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 9, "input_tokens": 9342, "output_tokens": 5012, "cost_cny": 0.0195}, "deepseek-v4-pro": {"calls": 9, "input_tokens": 14552, "output_tokens": 4052, "cost_cny": 0.068}}, "by_role": {"xfyun:auditor": {"calls": 9, "input_tokens": 5776, "output_tokens": 3853, "cost_cny": 0.0}, "deepseek:critic": {"calls": 9, "input_tokens": 9342, "output_tokens": 5012, "cost_cny": 0.0195}, "deepseek:judge": {"calls": 9, "input_tokens": 14552, "output_tokens": 4052, "cost_cny": 0.068}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 1 已确认, 1 已排除, 91 待验证 (来自 2026-07-16T03:54:54). |
| recon-agent | repository_analysis | completed | 识别 1449 个源码文件、32 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: compose / Express; 启动命令: docker compose -f docker-compose.yml up --build; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 93 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 74f0058d2946: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | a54f154d39d2: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | cd99449310fb: 2 轮迭代，覆盖率 0.67，裁决 Likely。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | a955f2df849a: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 2ec5c776aca9: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 4ebd0eafa34d: 1 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5fb143f90666 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fbf8f8040fab 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，59073c0012f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8acc05327f54 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6c545e801a0a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ce1975e79815 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，75507150254f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a11fb89dd0b6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，43d23d57c14c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ad3b2eebfd7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5f60e5db5384 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d49871bbda84 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2d367f190ea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，25f9ef642fd2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2708c106476e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d2a6d161ba26 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ae4607f932d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0479b651b30 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8fea6ce81e29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3a18547a3f0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0b372935dde1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7733dbbe23fd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，141b55c1219e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d04551f6a654 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，80688396425d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6bbf65101955 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8dad2025674a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0fcbbb62f589 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，77def8622414 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，343811da785a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3106eb676e51 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8ae3824092c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f0fea11c5262 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f78eadb07eab 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，480d235b283a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3b1c7186e091 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bc08741c3774 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7cd42cd4fa22 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5c68e1d90cea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e0e0cfeea78c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b2b32c756421 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d081ba8d80a9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aaf85913f05a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1d57207228c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4d213b230f94 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1b28346e88d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f30c1e0e3038 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4a8fba95b33a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6958c2f511e6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42e35fb865fd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f79d5592ed02 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，075e8ade4e5c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57c5ddae61d2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，50052b1aa013 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4a6c47cc0d6f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a2dbd82e893 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b684d31ab636 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，097462720aee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，74f42970ee01 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，870eafc24278 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，442522b83343 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f9cec54c4c5f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，11c89a264346 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b81f86b3784 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0f0daaf60306 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57952405b1d1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fa3a8aeeca36 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，222d822ee347 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c2967ce89a2e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0350946a4183 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，375c11d40b35 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ce96b1e334b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fcdf6350b1d4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cf791ee60fb7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0bbc48efa4ce 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d1ed219bf644 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c6d6f00211c9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1e64747768f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7556b3acb320 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c35e8a30a08c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb2e68f13018 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e061a9d0013f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，76752ece708e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ae34cea9942 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae4df671f32e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9f20fc4c4dc8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，25b0f923228c 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 93
- Reviewed findings: 6
- Validation artifacts: 2
- Evidence graphs: 93
- Evidence ledger entries: 216

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 166 | 6.21s | Rule scanner completed with 166 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\laravel-framework\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 41 | 22.26s | Semgrep completed with 41 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\laravel-framework\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 0.90s | Gitleaks completed with 0 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\laravel-framework\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Auth/Recaller.php` | 24 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Bus/DatabaseBatchRepository.php` | 262 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Bus/Queueable.php` | 193 | 不安全反序列化可能触发代码执行 | Likely | 0.67 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/ArrayStore.php` | 66 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 375 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 494 | 不安全反序列化可能触发代码执行 | Likely | 0.67 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/FileStore.php` | 223 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 306 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Encryption/Encrypter.php` | 151 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Events/CallQueuedListener.php` | 143 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Mail/Events/MessageSent.php` | 67 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Mail/Events/MessageSent.php` | 68 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Queue/CallQueuedHandler.php` | 54 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Queue/CallQueuedHandler.php` | 193 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Routing/Route.php` | 226 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Session/Store.php` | 98 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 107 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 215 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 369 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 114 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 159 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 484 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 56 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 76 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 304 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php` | 116 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Cache/RedisLock.php` | 51 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Cache/RedisStore.php` | 116 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Cache/RedisStore.php` | 133 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Console/Scheduling/Schedule.php` | 113 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Console/Scheduling/Schedule.php` | 182 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Concerns/ManagesTransactions.php` | 144 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Concerns/ManagesTransactions.php` | 260 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Connection.php` | 513 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Connectors/MySqlConnector.php` | 27 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Secret Exposure | `src/Illuminate/Database/Schema/MySqlSchemaState.php` | 70 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Secret Exposure | `src/Illuminate/Database/Schema/MySqlSchemaState.php` | 86 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/SqlServerConnection.php` | 33 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/SqlServerConnection.php` | 41 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/SqlServerConnection.php` | 48 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/Illuminate/Filesystem/Filesystem.php` | 320 | Executing non-constant commands. This can lead to command injection. | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Filesystem/Filesystem.php` | 320 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 77 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 124 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 227 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 241 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 284 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 300 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Connections/PhpRedisConnection.php` | 406 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Connections/PhpRedisConnection.php` | 421 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Connections/PhpRedisConnection.php` | 447 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php` | 107 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php` | 144 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Limiters/DurationLimiter.php` | 103 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 37 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 40 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 48 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 81 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 84 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 3 | Service 'memcached' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 8 | Service 'mysql' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 17 | Service 'redis' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 331 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 360 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 458 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 485 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Filesystem/Filesystem.php` | 270 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/ComposerScripts.php` | 58 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/ComposerScripts.php` | 62 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/ClearCompiledCommand.php` | 31 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/ClearCompiledCommand.php` | 35 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/UpCommand.php` | 38 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/UpCommand.php` | 41 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-601: URL Redirection to Untrusted Site ('Open Redirect') | `src/Illuminate/Routing/Router.php` | 259 | The `redirect()` method does not check its destination in any way. If you redirect to a URL provided by end-users, your application may be open to the unvalidated redirects security vulnerability. Consider using literal values or an allowlist to validate URLs. | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Auth/Notifications/VerifyEmail.php` | 66 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Auth/SessionGuard.php` | 728 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Auth/SessionGuard.php` | 738 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Cache/FileStore.php` | 256 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Cache/RedisTaggedCache.php` | 128 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Cache/TaggedCache.php` | 102 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Console/Scheduling/CallbackEvent.php` | 159 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Console/Scheduling/Event.php` | 210 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Console/Scheduling/Event.php` | 464 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Foundation/AliasLoader.php` | 103 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Http/Middleware/SetCacheHeaders.php` | 33 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Http/Request.php` | 552 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Routing/Middleware/ThrottleRequests.php` | 98 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Routing/Middleware/ThrottleRequests.php` | 171 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Routing/Middleware/ThrottleRequests.php` | 173 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Compilers/Compiler.php` | 51 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Compilers/Concerns/CompilesComponents.php` | 48 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Component.php` | 102 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Concerns/ManagesLayouts.php` | 171 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |

## Finding Details

### 1. 不安全反序列化可能触发代码执行

- Finding ID: `74f0058d2946`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Auth/Recaller.php:24`
- Scanner: multi-scanner

```text
$this->recaller = @unserialize($recaller, ['allowed_classes' => false]) ?: $recaller;
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Auth/Recaller.php:24 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CWE-499: The code contains a class with sensitive data, but the class does not explicitly deny serialization. The data can be accessed by serializing the class through another class.  Serializable classes are |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Auth/Recaller.php:24 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-499: The code contains a class with sensitive data, but the class does not explicitly deny serialization. The data can be accessed by serializing the class through another class.  Serializable classes are |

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

- 扫描器 `multi-scanner` 在 `src/Illuminate/Auth/Recaller.php:24` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 2. 不安全反序列化可能触发代码执行

- Finding ID: `a54f154d39d2`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Bus/DatabaseBatchRepository.php:262`
- Scanner: multi-scanner

```text
unserialize($batch->options),
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Bus/DatabaseBatchRepository.php:262 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Bus/DatabaseBatchRepository.php:262 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |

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

- 扫描器 `multi-scanner` 在 `src/Illuminate/Bus/DatabaseBatchRepository.php:262` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 3. 不安全反序列化可能触发代码执行

- Finding ID: `cd99449310fb`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Bus/Queueable.php:193`
- Scanner: multi-scanner

```text
dispatch(tap(unserialize(array_shift($this->chained)), function ($next) {
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Likely
- Coverage: 0.67
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Bus/Queueable.php:193 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Supported | multi-agent-llm-review-agent:fallback | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| 缺少类型校验或沙箱隔离 | Supported | multi-agent-llm-review-agent:fallback | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Bus/Queueable.php:193 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| multi-agent-llm-review-agent:fallback | propagation | Supported | medium | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| multi-agent-llm-review-agent:fallback | missing_guard | Supported | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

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
- Confidence: Medium
- Rationale: 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string.
- Risk adjustment: 若确认数据在队列传输中缺乏加密或签名校验，维持 Critical；若确认受 Laravel 默认加密机制严格保护，则严重性可下调至 Low 或 Info（作为防御深度不足的提醒）

Review evidence chain:

- src/Illuminate/Bus/Queueable.php:193 直接使用了 unserialize(array_shift($this->chained))
- 扫描器规则 php.lang.security.unserialize-use.unserialize-use 精确命中该不安全反序列化模式

Validation plan:

- 追踪 $this->chained 属性的赋值来源，确认其是否仅由受信任的内部代码（如 dispatch 方法）生成，还是可能接收外部不可信输入
- 检查 Laravel 队列系统的序列化与反序列化流程，确认在数据持久化到队列（如 Redis、数据库）时是否使用了 encrypt/decrypt 机制进行完整性校验，以判断攻击者是否能在中间人或直接访问队列存储的情况下篡改序列化数据
- 在测试环境中，构造一个包含已知 POP 利用链（如 Illuminate/Broadcasting/PendingBroadcast）的序列化对象，尝试通过直接修改队列存储中的数据或伪造请求注入 $this->chained，验证反序列化是否触发（非破坏性验证：仅调用 phpinfo() 或无害的 DNS 外带操作）

Possible false-positive conditions:

- 如果 $this->chained 的数据在入队和出队时均受到 Laravel 的加密签名保护，且加密密钥未泄露，则攻击者无法篡改序列化内容，此时为误报
- 如果该反序列化仅在同步派发中于内存中发生，且数据未经过不可信的持久化存储，则实际利用可能性极低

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

- 候选风险位于 `src/Illuminate/Bus/Queueable.php:193`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/laravel-framework/validation/cd99449310fb_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 4. 不安全反序列化可能触发代码执行

- Finding ID: `a955f2df849a`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/ArrayStore.php:66`
- Scanner: multi-scanner

```text
return $this->serializesValues ? unserialize($item['value']) : $item['value'];
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/ArrayStore.php:66 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Cache/ArrayStore.php:66 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |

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

- 扫描器 `multi-scanner` 在 `src/Illuminate/Cache/ArrayStore.php:66` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. 不安全反序列化可能触发代码执行

- Finding ID: `2ec5c776aca9`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/DatabaseStore.php:375`
- Scanner: multi-scanner

```text
return unserialize($value);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/DatabaseStore.php:375 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Cache/DatabaseStore.php:375 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |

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

- 扫描器 `multi-scanner` 在 `src/Illuminate/Cache/DatabaseStore.php:375` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. 不安全反序列化可能触发代码执行

- Finding ID: `4ebd0eafa34d`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/DynamoDbStore.php:494`
- Scanner: multi-scanner

```text
return unserialize($value);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Likely
- Coverage: 0.67
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/DynamoDbStore.php:494 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Supported | multi-agent-llm-review-agent:fallback | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| 缺少类型校验或沙箱隔离 | Supported | multi-agent-llm-review-agent:fallback | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Cache/DynamoDbStore.php:494 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| multi-agent-llm-review-agent:fallback | propagation | Supported | medium | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| multi-agent-llm-review-agent:fallback | missing_guard | Supported | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Likely
- Best reward: 10.4000
- Best coverage: 0.67
- Best path: ast_analysis(controllable_source, low) → heuristic_review(propagation, low) → safe_validation(verification, low) → llm_review(propagation, medium)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:fallback
- Verdict: likely_true_positive
- Confidence: Medium
- Rationale: 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string.
- Risk adjustment: 严重性可从 Critical 调整为 High 或 Medium，因为利用此漏洞的前提是攻击者必须具备对 DynamoDB 缓存数据的写入/投毒能力，而非直接通过前端请求输入触发，利用链的完整度依赖于环境配置和其他潜在缺陷

Review evidence chain:

- 第494行直接调用了PHP原生危险函数unserialize()，且未提供第二个参数进行类白名单限制
- 代码上下文显示在尝试将值转换为int和float失败后，直接将原始值传入unserialize()，未做任何安全校验
- 扫描器规则php.lang.security.unserialize-use准确命中了该危险模式

Validation plan:

- 在本地测试环境中配置Laravel使用DynamoDB缓存驱动，编写测试路由使用Cache::put()存入一个包含恶意__destruct()或__wakeup()的序列化对象，然后使用Cache::get()读取，观察是否成功触发析构或魔术方法
- 代码审计DynamoDbStore的get方法及上层调用，确认$value参数是否完全且仅来源于DynamoDB的原始响应，评估是否存在非预期的数据写入或缓存投毒风险

Possible false-positive conditions:

- DynamoDB缓存数据通常被认为是受信任的后端存储，如果DynamoDB访问凭证未泄露且无其他缓存投毒漏洞，攻击者无法控制反序列化的输入源
- Laravel框架可能在更高层级或配置中默认使用了其他序列化机制（如序列化为JSON），导致此unserialize方法在默认运行时流程中永远不会被执行到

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

- 候选风险位于 `src/Illuminate/Cache/DynamoDbStore.php:494`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/laravel-framework/validation/4ebd0eafa34d_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 7. 不安全反序列化可能触发代码执行

- Finding ID: `5fb143f90666`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/FileStore.php:223`
- Scanner: multi-scanner

```text
$data = unserialize(substr($contents, 10));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/FileStore.php:223 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Cache/FileStore.php:223 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

### 8. 不安全反序列化可能触发代码执行

- Finding ID: `fbf8f8040fab`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/RedisStore.php:306`
- Scanner: multi-scanner

```text
return is_numeric($value) ? $value : unserialize($value);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/RedisStore.php:306 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Cache/RedisStore.php:306 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

### 9. 不安全反序列化可能触发代码执行

- Finding ID: `59073c0012f8`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Encryption/Encrypter.php:151`
- Scanner: multi-scanner

```text
return $unserialize ? unserialize($decrypted) : $decrypted;
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Encryption/Encrypter.php:151 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Encryption/Encrypter.php:151 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. 不安全反序列化可能触发代码执行

- Finding ID: `8acc05327f54`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Events/CallQueuedListener.php:143`
- Scanner: multi-scanner

```text
$this->data = unserialize($this->data);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Events/CallQueuedListener.php:143 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Events/CallQueuedListener.php:143 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. 不安全反序列化可能触发代码执行

- Finding ID: `6c545e801a0a`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Mail/Events/MessageSent.php:67`
- Scanner: multi-scanner

```text
$this->message = unserialize(base64_decode($data['message']));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Mail/Events/MessageSent.php:67 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Mail/Events/MessageSent.php:67 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. 不安全反序列化可能触发代码执行

- Finding ID: `ce1975e79815`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Mail/Events/MessageSent.php:68`
- Scanner: multi-scanner

```text
$this->data = unserialize(base64_decode($data['data']));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Mail/Events/MessageSent.php:68 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Mail/Events/MessageSent.php:68 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. 不安全反序列化可能触发代码执行

- Finding ID: `75507150254f`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Queue/CallQueuedHandler.php:54`
- Scanner: multi-scanner

```text
$job, unserialize($data['command'])
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Queue/CallQueuedHandler.php:54 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Queue/CallQueuedHandler.php:54 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. 不安全反序列化可能触发代码执行

- Finding ID: `a11fb89dd0b6`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Queue/CallQueuedHandler.php:193`
- Scanner: multi-scanner

```text
$command = unserialize($data['command']);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Queue/CallQueuedHandler.php:193 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Queue/CallQueuedHandler.php:193 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. 不安全反序列化可能触发代码执行

- Finding ID: `43d23d57c14c`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Routing/Route.php:226`
- Scanner: multi-scanner

```text
$callable = unserialize($this->action['uses'])->getClosure();
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Routing/Route.php:226 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Routing/Route.php:226 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. 不安全反序列化可能触发代码执行

- Finding ID: `3ad3b2eebfd7`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Session/Store.php:98`
- Scanner: multi-scanner

```text
$data = @unserialize($this->prepareForUnserialize($data));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Session/Store.php:98 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/Illuminate/Session/Store.php:98 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. 不安全反序列化可能触发代码执行

- Finding ID: `5f60e5db5384`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DatabaseStore.php:107`
- Scanner: rule-based-scanner

```text
return $this->unserialize($cache->value);
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DatabaseStore.php:107 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/DatabaseStore.php:107 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. 不安全反序列化可能触发代码执行

- Finding ID: `d49871bbda84`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DatabaseStore.php:215`
- Scanner: rule-based-scanner

```text
$current = $this->unserialize($cache->value);
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DatabaseStore.php:215 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/DatabaseStore.php:215 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. 不安全反序列化可能触发代码执行

- Finding ID: `a2d367f190ea`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DatabaseStore.php:369`
- Scanner: rule-based-scanner

```text
protected function unserialize($value)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DatabaseStore.php:369 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/DatabaseStore.php:369 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. 不安全反序列化可能触发代码执行

- Finding ID: `25f9ef642fd2`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DynamoDbStore.php:114`
- Scanner: rule-based-scanner

```text
return $this->unserialize(
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DynamoDbStore.php:114 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/DynamoDbStore.php:114 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. 不安全反序列化可能触发代码执行

- Finding ID: `2708c106476e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DynamoDbStore.php:159`
- Scanner: rule-based-scanner

```text
$value = $this->unserialize(
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DynamoDbStore.php:159 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/DynamoDbStore.php:159 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. 不安全反序列化可能触发代码执行

- Finding ID: `d2a6d161ba26`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DynamoDbStore.php:484`
- Scanner: rule-based-scanner

```text
protected function unserialize($value)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DynamoDbStore.php:484 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/DynamoDbStore.php:484 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. 不安全反序列化可能触发代码执行

- Finding ID: `4ae4607f932d`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:56`
- Scanner: rule-based-scanner

```text
return ! is_null($value) ? $this->unserialize($value) : null;
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:56 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisStore.php:56 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. 不安全反序列化可能触发代码执行

- Finding ID: `a0479b651b30`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:76`
- Scanner: rule-based-scanner

```text
$results[$keys[$index]] = ! is_null($value) ? $this->unserialize($value) : null;
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:76 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisStore.php:76 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. 不安全反序列化可能触发代码执行

- Finding ID: `8fea6ce81e29`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:304`
- Scanner: rule-based-scanner

```text
protected function unserialize($value)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:304 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisStore.php:304 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. 发现危险动态执行函数

- Finding ID: `b3a18547a3f0`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php:116`
- Scanner: rule-based-scanner

```text
$connection->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php:116 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php:116 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. 发现危险动态执行函数

- Finding ID: `0b372935dde1`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisLock.php:51`
- Scanner: rule-based-scanner

```text
return (bool) $this->redis->eval(LuaScripts::releaseLock(), 1, $this->name, $this->owner);
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisLock.php:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisLock.php:51 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. 发现危险动态执行函数

- Finding ID: `7733dbbe23fd`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:116`
- Scanner: rule-based-scanner

```text
$this->connection()->exec();
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:116 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisStore.php:116 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. 发现危险动态执行函数

- Finding ID: `141b55c1219e`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:133`
- Scanner: rule-based-scanner

```text
return (bool) $this->connection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:133 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisStore.php:133 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. 发现危险动态执行函数

- Finding ID: `d04551f6a654`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Schedule.php:113`
- Scanner: rule-based-scanner

```text
return $this->exec(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Schedule.php:113 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Console/Scheduling/Schedule.php:113 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. 发现危险动态执行函数

- Finding ID: `80688396425d`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Schedule.php:182`
- Scanner: rule-based-scanner

```text
public function exec($command, array $parameters = [])
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Schedule.php:182 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Console/Scheduling/Schedule.php:182 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. 发现危险动态执行函数

- Finding ID: `6bbf65101955`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Concerns/ManagesTransactions.php:144`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Concerns/ManagesTransactions.php:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/Concerns/ManagesTransactions.php:144 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. 发现危险动态执行函数

- Finding ID: `8dad2025674a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Concerns/ManagesTransactions.php:260`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Concerns/ManagesTransactions.php:260 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/Concerns/ManagesTransactions.php:260 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. 发现危险动态执行函数

- Finding ID: `0fcbbb62f589`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:513`
- Scanner: rule-based-scanner

```text
$change = $this->getPdo()->exec($query) !== false
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Connection.php:513 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/Connection.php:513 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. 发现危险动态执行函数

- Finding ID: `77def8622414`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Connectors/MySqlConnector.php:27`
- Scanner: rule-based-scanner

```text
$connection->exec("use `{$config['database']}`;");
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Connectors/MySqlConnector.php:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/Connectors/MySqlConnector.php:27 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. 疑似硬编码密钥或口令

- Finding ID: `343811da785a`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Schema/MySqlSchemaState.php:70`
- Scanner: rule-based-scanner

```text
$process = $this->makeProcess('mysql --host="${:LARAVEL_LOAD_HOST}" --port="${:LARAVEL_LOAD_PORT}" --user="${:LARAVEL_LOAD_USER}" --password="${:LARAVEL_LOAD_PASSWORD}" --database="${:LARAVEL_LOAD_DATABASE}" < "${:LARAVEL_LOAD_PATH}"');
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Schema/MySqlSchemaState.php:70 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/Schema/MySqlSchemaState.php:70 |
| rule-based-scanner | secret_shape | Supported | low | 规则 `hardcoded-secret-generic` 命中了高风险代码模式。 |
| rule-based-scanner | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. 疑似硬编码密钥或口令

- Finding ID: `3106eb676e51`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Schema/MySqlSchemaState.php:86`
- Scanner: rule-based-scanner

```text
return 'mysqldump '.$gtidPurged.' --column-statistics=0 --skip-add-drop-table --skip-add-locks --skip-comments --skip-set-charset --tz-utc --host="${:LARAVEL_LOAD_HOST}" --port="${:LARAVEL_LOAD_PORT}" --user="${:LARAVEL_LOAD_USER}" --password="${:LARAVEL_LOAD_PASSWORD}" "${:LARAVEL_LOAD_DATABASE}"';
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Schema/MySqlSchemaState.php:86 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/Schema/MySqlSchemaState.php:86 |
| rule-based-scanner | secret_shape | Supported | low | 规则 `hardcoded-secret-generic` 命中了高风险代码模式。 |
| rule-based-scanner | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. 发现危险动态执行函数

- Finding ID: `8ae3824092c8`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/SqlServerConnection.php:33`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec('BEGIN TRAN');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/SqlServerConnection.php:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/SqlServerConnection.php:33 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. 发现危险动态执行函数

- Finding ID: `f0fea11c5262`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/SqlServerConnection.php:41`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec('COMMIT TRAN');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/SqlServerConnection.php:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/SqlServerConnection.php:41 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. 发现危险动态执行函数

- Finding ID: `f78eadb07eab`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/SqlServerConnection.php:48`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec('ROLLBACK TRAN');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/SqlServerConnection.php:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Database/SqlServerConnection.php:48 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. Executing non-constant commands. This can lead to command injection.

- Finding ID: `480d235b283a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Filesystem/Filesystem.php:320`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Filesystem/Filesystem.php:320 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Filesystem/Filesystem.php:320 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. 发现危险动态执行函数

- Finding ID: `3b1c7186e091`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Filesystem/Filesystem.php:320`
- Scanner: rule-based-scanner

```text
exec("mklink /{$mode} ".escapeshellarg($link).' '.escapeshellarg($target));
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Filesystem/Filesystem.php:320 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Filesystem/Filesystem.php:320 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. 发现危险动态执行函数

- Finding ID: `bc08741c3774`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:77`
- Scanner: rule-based-scanner

```text
return $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:77 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Queue/RedisQueue.php:77 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. 发现危险动态执行函数

- Finding ID: `7cd42cd4fa22`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:124`
- Scanner: rule-based-scanner

```text
$this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Queue/RedisQueue.php:124 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. 发现危险动态执行函数

- Finding ID: `5c68e1d90cea`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:227`
- Scanner: rule-based-scanner

```text
return $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:227 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Queue/RedisQueue.php:227 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. 发现危险动态执行函数

- Finding ID: `e0e0cfeea78c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:241`
- Scanner: rule-based-scanner

```text
$nextJob = $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:241 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Queue/RedisQueue.php:241 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. 发现危险动态执行函数

- Finding ID: `b2b32c756421`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:284`
- Scanner: rule-based-scanner

```text
$this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:284 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Queue/RedisQueue.php:284 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. 发现危险动态执行函数

- Finding ID: `d081ba8d80a9`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:300`
- Scanner: rule-based-scanner

```text
return $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:300 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Queue/RedisQueue.php:300 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. 发现危险动态执行函数

- Finding ID: `aaf85913f05a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Connections/PhpRedisConnection.php:406`
- Scanner: rule-based-scanner

```text
: tap($pipeline, $callback)->exec();
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Connections/PhpRedisConnection.php:406 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Redis/Connections/PhpRedisConnection.php:406 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. 发现危险动态执行函数

- Finding ID: `b1d57207228c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Connections/PhpRedisConnection.php:421`
- Scanner: rule-based-scanner

```text
: tap($transaction, $callback)->exec();
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Connections/PhpRedisConnection.php:421 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Redis/Connections/PhpRedisConnection.php:421 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. 发现危险动态执行函数

- Finding ID: `4d213b230f94`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Connections/PhpRedisConnection.php:447`
- Scanner: rule-based-scanner

```text
public function eval($script, $numberOfKeys, ...$arguments)
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Connections/PhpRedisConnection.php:447 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Redis/Connections/PhpRedisConnection.php:447 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. 发现危险动态执行函数

- Finding ID: `b1b28346e88d`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:107`
- Scanner: rule-based-scanner

```text
return $this->redis->eval(...array_merge(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:107 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:107 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. 发现危险动态执行函数

- Finding ID: `f30c1e0e3038`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:144`
- Scanner: rule-based-scanner

```text
$this->redis->eval($this->releaseScript(), 1, $key, $id);
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:144 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. 发现危险动态执行函数

- Finding ID: `4a8fba95b33a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Limiters/DurationLimiter.php:103`
- Scanner: rule-based-scanner

```text
$results = $this->redis->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Limiters/DurationLimiter.php:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Redis/Limiters/DurationLimiter.php:103 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6958c2f511e6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:37`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/tests.yml:37 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `42e35fb865fd`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:40`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/tests.yml:40 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `f79d5592ed02`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:48`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/tests.yml:48 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `075e8ade4e5c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:81`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:81 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/tests.yml:81 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `57c5ddae61d2`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:84`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/tests.yml:84 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. Service 'memcached' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `50052b1aa013`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:3`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:3 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:3 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. Service 'mysql' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this.

- Finding ID: `4a6c47cc0d6f`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:8`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:8 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:8 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. Service 'redis' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `2a2dbd82e893`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:17`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:17 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `b684d31ab636`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:331`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:331 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Database/Connection.php:331 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `097462720aee`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:360`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:360 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Database/Connection.php:360 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `74f42970ee01`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:458`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:458 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Database/Connection.php:458 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `870eafc24278`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:485`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:485 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Database/Connection.php:485 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `442522b83343`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Filesystem/Filesystem.php:270`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Filesystem/Filesystem.php:270 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Filesystem/Filesystem.php:270 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `f9cec54c4c5f`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/ComposerScripts.php:58`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/ComposerScripts.php:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Foundation/ComposerScripts.php:58 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `11c89a264346`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/ComposerScripts.php:62`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/ComposerScripts.php:62 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Foundation/ComposerScripts.php:62 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `4b81f86b3784`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/ClearCompiledCommand.php:31`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/ClearCompiledCommand.php:31 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Foundation/Console/ClearCompiledCommand.php:31 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `0f0daaf60306`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/ClearCompiledCommand.php:35`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/ClearCompiledCommand.php:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Foundation/Console/ClearCompiledCommand.php:35 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `57952405b1d1`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/UpCommand.php:38`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/UpCommand.php:38 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Foundation/Console/UpCommand.php:38 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `fa3a8aeeca36`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/UpCommand.php:41`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/UpCommand.php:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Foundation/Console/UpCommand.php:41 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. The `redirect()` method does not check its destination in any way. If you redirect to a URL provided by end-users, your application may be open to the unvalidated redirects security vulnerability. Consider using literal values or an allowlist to validate URLs.

- Finding ID: `222d822ee347`
- Category: CWE-601: URL Redirection to Untrusted Site ('Open Redirect')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Router.php:259`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.symfony.security.audit.symfony-non-literal-redirect.symfony-non-literal-redirect` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 重定向目标来自外部输入; 缺少目标白名单校验; 验证重定向是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Routing/Router.php:259 |
| 存在重定向函数调用 | Supported | semgrep | Semgrep rule `php.symfony.security.audit.symfony-non-literal-redirect.symfony-non-literal-redirect` matched this code location. |
| 重定向目标来自外部输入 | Unknown | - | - |
| 缺少目标白名单校验 | Unknown | - | - |
| 验证重定向是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/Illuminate/Routing/Router.php:259 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.symfony.security.audit.symfony-non-literal-redirect.symfony-non-literal-redirect` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. 使用弱加密算法或不安全哈希

- Finding ID: `c2967ce89a2e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Auth/Notifications/VerifyEmail.php:66`
- Scanner: rule-based-scanner

```text
'hash' => sha1($notifiable->getEmailForVerification()),
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Auth/Notifications/VerifyEmail.php:66 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Auth/Notifications/VerifyEmail.php:66 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. 使用弱加密算法或不安全哈希

- Finding ID: `0350946a4183`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Auth/SessionGuard.php:728`
- Scanner: rule-based-scanner

```text
return 'login_'.$this->name.'_'.sha1(static::class);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Auth/SessionGuard.php:728 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Auth/SessionGuard.php:728 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. 使用弱加密算法或不安全哈希

- Finding ID: `375c11d40b35`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Auth/SessionGuard.php:738`
- Scanner: rule-based-scanner

```text
return 'remember_'.$this->name.'_'.sha1(static::class);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Auth/SessionGuard.php:738 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Auth/SessionGuard.php:738 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. 使用弱加密算法或不安全哈希

- Finding ID: `3ce96b1e334b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Cache/FileStore.php:256`
- Scanner: rule-based-scanner

```text
$parts = array_slice(str_split($hash = sha1($key), 2), 0, 2);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/FileStore.php:256 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/FileStore.php:256 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. 使用弱加密算法或不安全哈希

- Finding ID: `fcdf6350b1d4`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisTaggedCache.php:128`
- Scanner: rule-based-scanner

```text
$fullKey = $this->store->getPrefix().sha1($namespace).':'.$key;
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisTaggedCache.php:128 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/RedisTaggedCache.php:128 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. 使用弱加密算法或不安全哈希

- Finding ID: `cf791ee60fb7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Cache/TaggedCache.php:102`
- Scanner: rule-based-scanner

```text
return sha1($this->tags->getNamespace()).':'.$key;
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/TaggedCache.php:102 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Cache/TaggedCache.php:102 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. 使用弱加密算法或不安全哈希

- Finding ID: `0bbc48efa4ce`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/CallbackEvent.php:159`
- Scanner: rule-based-scanner

```text
return 'framework/schedule-'.sha1($this->description);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/CallbackEvent.php:159 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Console/Scheduling/CallbackEvent.php:159 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. 使用弱加密算法或不安全哈希

- Finding ID: `d1ed219bf644`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Event.php:210`
- Scanner: rule-based-scanner

```text
return 'framework'.DIRECTORY_SEPARATOR.'schedule-'.sha1($this->expression.$this->command);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Event.php:210 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Console/Scheduling/Event.php:210 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. 使用弱加密算法或不安全哈希

- Finding ID: `c6d6f00211c9`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Event.php:464`
- Scanner: rule-based-scanner

```text
$this->sendOutputTo(storage_path('logs/schedule-'.sha1($this->mutexName()).'.log'));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Event.php:464 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Console/Scheduling/Event.php:464 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. 使用弱加密算法或不安全哈希

- Finding ID: `b1e64747768f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/AliasLoader.php:103`
- Scanner: rule-based-scanner

```text
if (is_file($path = storage_path('framework/cache/facade-'.sha1($alias).'.php'))) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Foundation/AliasLoader.php:103 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Foundation/AliasLoader.php:103 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. 使用弱加密算法或不安全哈希

- Finding ID: `7556b3acb320`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Http/Middleware/SetCacheHeaders.php:33`
- Scanner: rule-based-scanner

```text
$options['etag'] = md5($response->getContent());
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Http/Middleware/SetCacheHeaders.php:33 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Http/Middleware/SetCacheHeaders.php:33 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. 使用弱加密算法或不安全哈希

- Finding ID: `c35e8a30a08c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Http/Request.php:552`
- Scanner: rule-based-scanner

```text
return sha1(implode('|', array_merge(
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Http/Request.php:552 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Http/Request.php:552 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. 使用弱加密算法或不安全哈希

- Finding ID: `eb2e68f13018`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Middleware/ThrottleRequests.php:98`
- Scanner: rule-based-scanner

```text
'key' => md5($limiterName.$limit->key),
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Routing/Middleware/ThrottleRequests.php:98 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Routing/Middleware/ThrottleRequests.php:98 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. 使用弱加密算法或不安全哈希

- Finding ID: `e061a9d0013f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Middleware/ThrottleRequests.php:171`
- Scanner: rule-based-scanner

```text
return sha1($user->getAuthIdentifier());
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Routing/Middleware/ThrottleRequests.php:171 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Routing/Middleware/ThrottleRequests.php:171 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. 使用弱加密算法或不安全哈希

- Finding ID: `76752ece708e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Middleware/ThrottleRequests.php:173`
- Scanner: rule-based-scanner

```text
return sha1($route->getDomain().'|'.$request->ip());
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Routing/Middleware/ThrottleRequests.php:173 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/Routing/Middleware/ThrottleRequests.php:173 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. 使用弱加密算法或不安全哈希

- Finding ID: `3ae34cea9942`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Compilers/Compiler.php:51`
- Scanner: rule-based-scanner

```text
return $this->cachePath.'/'.sha1($path).'.php';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Compilers/Compiler.php:51 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/View/Compilers/Compiler.php:51 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. 使用弱加密算法或不安全哈希

- Finding ID: `ae4df671f32e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Compilers/Concerns/CompilesComponents.php:48`
- Scanner: rule-based-scanner

```text
static::$componentHashStack[] = $hash = sha1($component);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Compilers/Concerns/CompilesComponents.php:48 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/View/Compilers/Concerns/CompilesComponents.php:48 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. 使用弱加密算法或不安全哈希

- Finding ID: `9f20fc4c4dc8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Component.php:102`
- Scanner: rule-based-scanner

```text
if (! is_file($viewFile = $directory.'/'.sha1($contents).'.blade.php')) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Component.php:102 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/View/Component.php:102 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. 使用弱加密算法或不安全哈希

- Finding ID: `25b0f923228c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Concerns/ManagesLayouts.php:171`
- Scanner: rule-based-scanner

```text
static::$parentPlaceholder[$section] = '##parent-placeholder-'.sha1($section).'##';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Concerns/ManagesLayouts.php:171 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/Illuminate/View/Concerns/ManagesLayouts.php:171 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
