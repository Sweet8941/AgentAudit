# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\curl-master`
- Source files: 769
- Languages: C(483), C/C++(238), Python(33), Shell(15)
- Frameworks: Express
- Dependency files: tests/http/requirements.txt, tests/requirements.txt
- Entry points: 0
- Symbols indexed: 492
- Data-flow facts: 1500

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 442
- Critical / High: 94
- Priority triage: 0
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{"raw": 618, "after_filter": 442, "after_dedup": 442, "security": 442, "quality": 0, "priority": 0, "review": 94, "context": 348}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.041, "total_input_tokens": 16096, "total_output_tokens": 3936, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 2242, "output_tokens": 1244, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5652, "output_tokens": 1362, "cost_cny": 0.0084}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 8202, "output_tokens": 1330, "cost_cny": 0.0326}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 2242, "output_tokens": 1244, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5652, "output_tokens": 1362, "cost_cny": 0.0084}, "deepseek:judge": {"calls": 3, "input_tokens": 8202, "output_tokens": 1330, "cost_cny": 0.0326}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 1 已确认, 0 已排除, 441 待验证 (来自 2026-07-16T04:49:40). |
| recon-agent | repository_analysis | completed | 识别 769 个源码文件、2 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / Express; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 442 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 70090e808cea: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | d131d0146edf: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 33b13b685d16: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 1d3f6e39d58c: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 244e8ab867be: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | d38c9a0b2570: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | c4be905511e3: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | ba43e7eb4ffa: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | c8328bde3f21: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | ca61ecc63cb2: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | ad8dc832f251: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 3d8c113706a7: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 9ab2d92cc060: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，75889381b90f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f9a1916791e7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e55e6ce4361 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9a01e57d8b87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c3bd0d178e0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，153f72860eb8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，98b75b088489 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c8f511d24683 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e1263cde7d21 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d89af6abce60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9c177883c85e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，378ecca725c5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45b5fec8372e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，418402980e7b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，448f06185ae8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，318408868d34 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4c8e75a1a180 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eefa830356d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，40a9485f8059 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c53b70ddb750 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d579c1bc9309 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ca6d3758dd3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0d644599c702 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，404982fc2fae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，688c0a509949 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，00af3f2a558b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，059af2b816c0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8ad6dba7da2c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，59595b597e06 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，193a781e1e3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9386e1a16a3b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，740b0ea1eeaa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e141acb83c9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ac42ae6f9170 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cb2f5bbfad10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4875b2e939d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1047db95a7b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5292ea1e5a16 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5d39a904bc74 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，46bf1d4a64a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8275ea5724a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1b0a8c697605 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，06eab959d419 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，88215eab5e0b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dc3b5de37c54 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7a443a40984b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6e762b3e212d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，edcee63e033f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a86f0b0b323f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a027b9456fca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7d95ece38155 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85d47a32f21c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，368900834c39 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，61eb13473f57 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f87c037868bb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45b2f1a5b496 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，636c8b93e0f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，14107cb098a9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，56594830779b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e3007ce367a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，88e0192fd183 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，442e09645341 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，20eca8435aa6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cb57f8d26c11 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3be2ca175536 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6affefb6abbb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93a6e09b0970 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6c0cf1eec73d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b44862bc684c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，54915020502f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d87c750731d2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，316216cdfaf4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b07596cfdd04 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，06a99f4be507 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，666f950edf4a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，50d9c057aec2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4d9d3de00ca5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3fc2179ede7d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7bb6afcaac20 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb9d754563a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c3768f9feb8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a4128316b1d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d787cc40d1c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d87bdccd011a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c988380a979 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，53470007abd2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d0ad57dd3e14 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bb77a6378710 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af428b6061d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，096ddffa5f55 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64a552088dc4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19d92b0ffab9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，df6ed51cf948 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5293583ef426 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f4e52fb42d03 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，32d11f730c8b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0d1cbfb07e8b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，501683d75359 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a3c1258f41d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bcfac5c5dc4e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a9a8bdffbf85 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，53d966f58b4b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e7b0dfd4c88 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5e2e44f44d2b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e104e9373d3c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5d1d3517125c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e6bd724079a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c64cf3280a03 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ec937f1a9e70 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8be1d09b7792 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，437f7131f8b8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，24b36d2f6926 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，63dee35f08c6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ee9d3a9ed7e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5dceb99f2b8c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，812499cf9a4f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fa2bba41a335 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0dc455e1082f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19171855233b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cbef90277252 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c60f6924aac6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b4b44804801b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f7304ec76ab0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，26962088eca5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7b3d008d427a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b552d8efaeac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b2917be564eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fe5a0976c7a7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd3d6f26330f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，86339d8696c7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，708d518c8506 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9c09f262412a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ce3f5b002c9f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，18052b6a4c1c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，78bc66da2c3d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c0cc5bd1d6c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c00529267371 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，22a5ee75fa9b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64f99fb62078 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af8ec80c1019 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，142f0bd8b0e0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1379f101633c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bd93ee27d83b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，35a56b22b609 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2c56e86b20fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fed4eead2de3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a572ffb019ae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f6aea95e6596 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f06c03cab592 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ddb2feee70a7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，736fc1e5d4ea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b175a7ab9c99 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7ef8bebf783c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c6078fd37b7a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd13c8f6d2bb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，383741242352 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1f47e0e6a40a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9bcc9ccc0140 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9aa4172e822f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，25104d0ab9d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8bde689ef8a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，43d9194b0edc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b65f03fec9c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，db658f0d214b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，68c641517699 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f61a884f012d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8b9c0e153d87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1fcdf9cff4ca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f9b07c412420 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fca49222812e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b035677ab581 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，21436ec9ee1b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a8841efddc83 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9c170f699b74 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7ea7b16080d0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，49c897fbd595 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6fcb0e508d3f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a25ddcb1c383 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，efd1fb76141a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，041188333061 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9eab910e6956 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e5848254567 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8bc149443885 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2c5cd610cfef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3d48d47736af 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，62769a3f6cf6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c5b55330f987 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5e3246d80d4b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，78e321405ecd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，92da9182e8be 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ac1bb3c8a3a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c31ffef04ae6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，992d1cd40a27 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7dd55bd6e303 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff2acee16b1c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f32128232db1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2752d1687a27 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7fcde2798eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d17be9c38be 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6366d759405d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e1c89ee5ede5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7a15f0fb8b1c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb03050f125d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13cdbff6a0d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，794092a4b35b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，863df8641b3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2b4a3018ec9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19750d28b965 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c6375e5b36c0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c9d3347994ac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，28e38ee3506d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ee9ff4100b6d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，65632d842378 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，985120cfe7ad 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ac53182de6e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a89d4134f637 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，354161445f16 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17f0f6dc41fe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，72f7dd79fd36 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17068a7cf4f6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1665fa4f5441 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa1c3eb220c1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7b59f1753151 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5fefe13b5053 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5750318e7727 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93725b2bc7c3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，930ac77eb1c7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e4f4b01ae387 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bfe59aa827ff 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ca4148fdd3e9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，868639ae27e1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f8d29c3463aa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e1f09074d56 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，84ccbd88b06d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff64e58de8f6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6d9fba8b399e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，88ca12529cda 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b234cf64749b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0f0df4f0f5d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e9b8f36b782 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c4db5d9edaa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9fe1883abdf8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cb3836f25d72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e3bcfb6523c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f1af8764fa97 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e1ba5af20b80 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9c013d288a7e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ac419b755c35 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7ef0db8eb70 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f4f090b01190 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b2cf83e53b6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f811fb99fc45 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ce5b182b3621 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4379ae6bc856 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0425745810a3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，04d8b7c9b7a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d371cc90db1b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cf804d7cd4b5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f72c378b67a2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eab1559b2f55 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2b88931ec7d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，44ac822359aa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3a06c3bdb87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69c0a821a39a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f70a4292251 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，91b83e7b0daa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2ae6c5982fc3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9bd26ea09327 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7262a69239c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f3696ba3dbb3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9b83423f6700 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3babedbcf1fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa3cc395d890 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4af853f1182f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4a44250f2f77 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8927f27da1ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0beb10f40171 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e51dfb156f18 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e3de62a54770 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，04c73a7ccd94 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e53999d8b62 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41a8fc2ac42b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c87a85dfb0de 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bc5442cb9bf4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3a03b2f3c9e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，61f85f881db5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba9505f23151 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，94aec863a92e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，118da945bc5a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，37f68f6d7d46 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f35aa15822de 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c66e4c060cf5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c2d497362d4d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，37ec4afa2bf2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8b964351cbbe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6ee72f66d97f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，62e712d96eb8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c7a4f7be48d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a23d99ac2f79 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2e2dc0a9aa5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，091e0d179f65 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64b07c3b0068 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，387ef8fb9626 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3b62c2b696b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，167e19876cca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7125b07cd8c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，321d5279e54a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，90b88ff4bef3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3509d18d9bc6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1878bdc4a09b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6714e36ea71b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9fda464e054e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e54a12614fdf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aca8399040f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1f574ad6b134 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，007c37160681 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6e4bb5857fc0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17c8e8d748c3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，098b8651ec97 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cca6baf0c66f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，00c3f806feb3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8499a1bda85e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，162bcb1d6e71 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6018d7a6fa2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ec5ae93edbb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1454a8c4585 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2cd7387bcc50 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ccb1d1f7e0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d07899760cf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7b60ad150464 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，078561f02e38 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8506d5081035 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，520d0376990b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6380f29e4d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，933d21770957 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c3083923888d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ea0f54f69d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，01b0776659d7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，20992774a0e1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6cc8fde57055 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57c1c65d426b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97887dff0ef7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，60cd0966cadf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c64c3df4be91 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，76c2f72506a3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad2a3b6384b8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d6d6d7c2f4c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，46807541496c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cb4f5b33f7b1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7e9b25eeba8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7f546b98b2fd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bd27b3f31ae7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，48970b453fb4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，90ae563f5b28 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f1999a1e2bb6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，994602563d41 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c06a9de44dd1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7bb5141c9e73 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b6a842ee6c5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，07001a7fbfde 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，02d81899e17b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d0fdc52a76ee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff4f28a2ea32 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6ebbe1c5942c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3eb2bada9e45 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，16d12f46fe43 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，59f73a57bc77 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c2b1044c3dff 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d9e4e15ea44 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c2d4ceba6a8e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2b2568378739 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，924f5422034e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f40e9fc39797 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，26ef3e6614c3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1ded5d8f41de 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c31e29450fe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3714e5b9be7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb86b54f15c9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，76a6ba13bd6e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e35424bcded6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d59373ad35d1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，950ea6a2fb13 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2076c2501469 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d09102243cc5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5247083f3445 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f36b2b47aa20 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，428f3fcab71c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，199cf5389c2b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1e9459547523 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1abe8e9a2e71 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b26afb6d2e4e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e4ae0a354a6f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5765e6314f62 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6f458ce3087 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，efc488a62391 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0f976f3e0c17 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，311a69b18cdf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fcac48e5c26d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3af2061f3e8d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e03e6b7e458b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，847c3a5cce24 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f8b6e6b32992 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41b070a25ba7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17ba5aae8114 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ca41268a6bbf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e940df3241f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，271d03f53c31 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eecfd85f86de 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c2b1e213ce2a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e15039a4ea27 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f04b734f9e89 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，14a0ca5d0490 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，83818adc7de1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0bf7b4e1a97e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0e3305b95d7a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f7f354ed1aa8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e36bbabd02c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a621556793fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a789fc4ed49 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d0597b29b7f9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c88a3dda357 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0762bdb80a79 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5952f854dadd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42f1906356a4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，02ad36e9e704 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e63657d1a01d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，29dadbb8d339 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，32ad03752c0c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，df0a4f27fb55 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 442
- Reviewed findings: 3
- Validation artifacts: 12
- Evidence graphs: 442
- Evidence ledger entries: 1179

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 537 | 6.09s | Rule scanner completed with 537 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\curl\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 56 | 35.36s | Semgrep completed with 56 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\curl\tool-execution\semgrep-execution.json |
| gitleaks | completed | 25 | 1.47s | Gitleaks completed with 25 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\curl\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/linux.yml` | 305 | A `run:` step pipes the output of `curl` or `wget` directly into a shell interpreter. This is the "curl \| bash" install pattern — if the remote server is compromised or the URL is hijacked, an attacker can execute arbitrary code in your CI runner. Consider downloading the file first, verifying its checksum or signature, and then executing it. | Needs Review | 0.50 |
| High | review | Buffer Overflow | `include/curl/mprintf.h` | 54 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/asyn-ares.c` | 471 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/asyn-ares.c` | 760 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/cf-socket.c` | 386 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/cf-socket.c` | 616 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/cf-socket.c` | 619 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/cf-socket.c` | 690 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/cf-socket.c` | 935 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/cf-socket.c` | 937 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/connect.c` | 463 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/content_encoding.c` | 893 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curl_ntlm_core.c` | 48 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curl_ntlm_wb.c` | 342 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curl_path.c` | 181 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curl_trc.c` | 98 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curlx.h` | 88 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curlx.h` | 98 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curlx.h` | 102 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/curlx.h` | 109 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 270 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 978 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 988 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 1042 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 1043 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 1124 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 1125 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 1154 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 1155 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.c` | 3133 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ftp.h` | 157 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/hostip.c` | 549 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/hostip.c` | 586 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/hsts.c` | 320 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/http_aws_sigv4.c` | 176 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/http_aws_sigv4.c` | 581 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/imap.c` | 1490 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/inet_ntop.c` | 80 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/inet_ntop.c` | 177 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/krb5.c` | 86 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/krb5.c` | 216 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/krb5.c` | 218 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/krb5.c` | 727 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/mime.c` | 622 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/mprintf.c` | 975 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/mprintf.c` | 1161 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/multi.c` | 1155 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/multi.c` | 1234 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/progress.c` | 44 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/setup-os400.h` | 134 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/smb.c` | 320 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/smb.c` | 327 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/smb.c` | 731 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/socketpair.c` | 108 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/socks.c` | 43 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/socks.c` | 430 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/socks_gssapi.c` | 71 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/socks_gssapi.c` | 80 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/socks_gssapi.c` | 92 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/tftp.c` | 391 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/tftp.c` | 493 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/transfer.c` | 1288 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/url.c` | 2089 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/urlapi.c` | 612 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/urldata.h` | 832 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/urldata.h` | 898 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vauth/digest.c` | 291 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vquic/curl_ngtcp2.c` | 2449 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vquic/curl_quiche.c` | 1390 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/bearssl.c` | 1213 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/gtls.c` | 593 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/gtls.c` | 594 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/gtls.c` | 1663 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/mbedtls.c` | 1274 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/openssl.c` | 786 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/openssl.c` | 3066 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/openssl.c` | 3916 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/openssl.c` | 4815 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/schannel.c` | 2822 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/sectransp.c` | 963 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/sectransp.c` | 993 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/sectransp.c` | 3484 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/vtls.c` | 1217 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/vtls.c` | 1325 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/vtls/wolfssl.c` | 1396 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `lib/ws.c` | 581 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `packages/OS400/os400sys.c` | 722 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `packages/OS400/os400sys.c` | 753 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `packages/OS400/os400sys.c` | 784 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `packages/OS400/os400sys.c` | 962 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/tool_dirhie.c` | 147 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/tool_getparam.c` | 658 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/tool_main.c` | 119 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/tool_progress.c` | 113 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/awslc.yml` | 63 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/awslc.yml` | 83 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/awslc.yml` | 122 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/awslc.yml` | 142 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 54 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 58 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 66 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 80 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/hacktoberfest-accepted.yml` | 29 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/label.yml` | 24 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linkcheck.yml` | 33 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linkcheck.yml` | 34 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 180 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 194 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 215 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 234 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 251 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 269 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 287 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 314 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux.yml` | 356 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/linux32.yml` | 70 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/macos.yml` | 167 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/macos.yml` | 233 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ngtcp2-linux.yml` | 97 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ngtcp2-linux.yml` | 121 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ngtcp2-linux.yml` | 149 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ngtcp2-linux.yml` | 175 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ngtcp2-linux.yml` | 217 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ngtcp2-linux.yml` | 240 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/proselint.yml` | 32 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/quiche-linux.yml` | 84 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/quiche-linux.yml` | 128 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/quiche-linux.yml` | 156 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/quiche-linux.yml` | 179 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/reuse.yml` | 27 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/reuse.yml` | 29 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/spellcheck.yml` | 34 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/spellcheck.yml` | 64 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/torture.yml` | 75 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/wolfssl.yml` | 85 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `packages/OS400/initscript.sh` | 144 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `packages/OS400/initscript.sh` | 147 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-20: Improper Input Validation | `packages/OS400/initscript.sh` | 158 | The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_dirhie.c` | 122 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_dirhie.c` | 126 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_getparam.c` | 698 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_getparam.c` | 733 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_getparam.c` | 2210 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_getparam.c` | 2218 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_paramhlp.c` | 365 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/tool_paramhlp.c` | 367 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 188 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 190 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 193 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 199 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 429 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 1016 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 1017 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 2830 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 3064 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 3066 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 3068 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 3088 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 3093 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/curl.h` | 3106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/easy.h` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/header.h` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/header.h` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/websockets.h` | 32 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/websockets.h` | 33 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/curl/websockets.h` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/altsvc.h` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/asyn-ares.c` | 102 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.c` | 99 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 55 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 99 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 100 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 101 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufq.h` | 102 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufref.h` | 33 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/bufref.h` | 35 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cf-socket.c` | 774 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cf-socket.c` | 776 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cf-socket.c` | 780 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cf-socket.c` | 782 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cf-socket.c` | 783 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cfilters.h` | 168 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cfilters.h` | 169 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cfilters.h` | 190 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/conncache.h` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/conncache.h` | 83 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/connect.c` | 352 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/content_encoding.c` | 201 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/content_encoding.h` | 31 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cookie.c` | 837 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cookie.h` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cookie.h` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/cookie.h` | 68 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_addrinfo.c` | 277 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_hmac.h` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_hmac.h` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_hmac.h` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_md5.h` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_md5.h` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_ntlm_core.c` | 425 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_rtmp.c` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_rtmp.c` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_sasl.c` | 63 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_sasl.h` | 110 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_sasl.h` | 114 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_sasl.h` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_threads.c` | 93 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_threads.c` | 143 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/curl_threads.c` | 145 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/doh.c` | 176 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/doh.c` | 495 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/doh.c` | 797 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/doh.h` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynbuf.c` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynbuf.h` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynbuf.h` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynbuf.h` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynbuf.h` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynhds.h` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynhds.h` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynhds.h` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynhds.h` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/dynhds.h` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/easy.c` | 396 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/easy.c` | 398 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/easy.c` | 400 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/easy.c` | 612 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/file.h` | 35 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftp.h` | 137 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftp.h` | 138 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftp.h` | 139 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftp.h` | 140 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftp.h` | 141 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftplistparser.c` | 370 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ftplistparser.c` | 395 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/headers.c` | 227 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/headers.c` | 228 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/headers.c` | 283 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/headers.h` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/hostip.c` | 409 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/hostip.c` | 419 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http.c` | 1250 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http.c` | 1773 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http.c` | 1920 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http.c` | 2878 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 132 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 181 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 186 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 187 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 189 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 455 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 858 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/http2.c` | 1624 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/inet_pton.c` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/krb5.c` | 752 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ldap.c` | 117 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/memdebug.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mime.h` | 84 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mime.h` | 85 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mime.h` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mime.h` | 114 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mime.h` | 130 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mprintf.c` | 153 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mprintf.c` | 154 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mprintf.c` | 586 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mprintf.c` | 587 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mqtt.h` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/mqtt.h` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multi.c` | 227 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multi.c` | 229 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multi.c` | 231 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multi.c` | 232 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multihandle.h` | 96 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multihandle.h` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multihandle.h` | 139 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multihandle.h` | 142 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/multihandle.h` | 145 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/netrc.c` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/openldap.c` | 192 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/openldap.c` | 193 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/parsedate.c` | 360 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/parsedate.c` | 361 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/parsedate.c` | 362 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/parsedate.c` | 370 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/pingpong.h` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/pingpong.h` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/pingpong.h` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/pingpong.h` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/pop3.h` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/pop3.h` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/progress.c` | 406 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/rtsp.h` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/rtsp.h` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/share.h` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/smtp.h` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/smtp.h` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/tftp.c` | 711 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/timeval.h` | 33 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/transfer.c` | 141 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/transfer.c` | 428 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urlapi.c` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 287 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 297 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 318 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 319 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 328 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 329 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 330 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 331 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 357 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 583 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 643 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 644 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 657 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 662 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 812 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 817 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1066 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1071 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1072 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1073 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1076 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1113 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1114 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1119 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1120 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1121 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1125 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1136 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1138 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1163 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1164 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1217 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1220 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1261 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1339 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1341 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1343 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1344 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1346 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1347 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1387 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1388 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1389 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1637 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1638 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1639 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1688 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1689 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1690 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1691 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1692 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1694 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1697 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1700 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1701 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1732 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1733 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1734 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1747 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1766 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1767 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1772 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1776 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1781 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1802 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1803 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1805 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1807 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/urldata.h` | 1814 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vauth/digest.c` | 168 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vauth/ntlm.c` | 367 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/version.c` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_msh3.c` | 112 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_msh3.c` | 142 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 163 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 184 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 185 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 186 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 189 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 1979 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/curl_ngtcp2.c` | 2130 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/vquic_int.h` | 41 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/vquic_int.h` | 42 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/vquic_int.h` | 43 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vquic/vquic_int.h` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vssh/ssh.h` | 152 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vssh/ssh.h` | 155 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vssh/ssh.h` | 163 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vssh/ssh.h` | 173 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vssh/ssh.h` | 174 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/openssl.c` | 2115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/sectransp.c` | 1015 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/sectransp.c` | 3188 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/vtls.c` | 755 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/vtls_int.h` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/vtls_int.h` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/vtls_int.h` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/vtls/x509asn1.c` | 965 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ws.h` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ws.h` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `lib/ws.h` | 59 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `packages/OS400/ccsidcurl.c` | 400 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `packages/OS400/ccsidcurl.c` | 714 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `packages/OS400/ccsidcurl.c` | 1034 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `packages/OS400/os400sys.c` | 71 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cb_hdr.c` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cb_wrt.c` | 93 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cb_wrt.c` | 160 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 58 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 102 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 196 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 221 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 229 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 232 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 233 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 238 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 239 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 252 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 279 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 313 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_cfgable.h` | 317 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_easysrc.h` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_easysrc.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_getparam.c` | 1008 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_getpass.c` | 74 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_operate.c` | 2232 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_operate.h` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_sdecls.h` | 90 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_sdecls.h` | 91 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_setopt.c` | 318 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_urlglob.c` | 92 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_urlglob.c` | 370 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_urlglob.h` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tool_urlglob.h` | 70 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/var.h` | 34 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. A `run:` step pipes the output of `curl` or `wget` directly into a shell interpreter. This is the "curl | bash" install pattern — if the remote server is compromised or the URL is hijacked, an attacker can execute arbitrary code in your CI runner. Consider downloading the file first, verifying its checksum or signature, and then executing it.

- Finding ID: `70090e808cea`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/linux.yml:305`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.gha-curl-pipe-shell.gha-curl-pipe-shell` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:305 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.gha-curl-pipe-shell.gha-curl-pipe-shell` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-96: The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes code syntax before inserting the input into an executable resource, such as a library, conf |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:305 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.gha-curl-pipe-shell.gha-curl-pipe-shell` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-22: The product uses external input to construct a pathname that is intended to identify a file or directory that is located underneath a restricted parent directory, but the product does not properly neu |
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

- 发现命令执行 API 调用 `.github/workflows/linux.yml:305`。
- 命令字符串疑似包含动态拼接内容。
- 若动态内容来自外部输入，攻击者可能追加额外命令或改变参数语义。

Validation plan:

- 追踪命令参数来源，确认是否来自请求参数、表单、配置文件或 CLI。
- 在本地沙箱使用 harmless payload，例如追加 `echo audit_test`，验证是否会改变命令行为。
- 改用参数数组调用并关闭 shell 后，再确认 payload 不再改变命令行语义。

Possible false-positive conditions:

- 如果参数经过严格白名单校验，或命令 API 未启用 shell，风险可能降低。

### 2. C/C++ 不安全内存操作函数

- Finding ID: `d131d0146edf`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/curl/mprintf.h:54`
- Scanner: rule-based-scanner

```text
CURL_EXTERN int curl_mvsprintf(char *buffer, const char *format, va_list args)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/mprintf.h:54 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/mprintf.h:54 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 扫描器仅基于函数名匹配规则，但该位置仅为头文件中的函数声明，无实际可执行代码。curl_mvsprintf 是 curl 内部自定义函数，其实现可能包含安全机制，且 CURL_TEMP_PRINTF 宏提供了编译期格式字符串检查。此外，所有数据流线索均来自测试代码，不涉及 curl_mvsprintf 的调用，无实际攻击路径。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.40
- Best path: safe_validation(verification, low)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: 扫描器仅基于函数名匹配规则，但该位置仅为头文件中的函数声明，无实际可执行代码。curl_mvsprintf 是 curl 内部自定义函数，其实现可能包含安全机制，且 CURL_TEMP_PRINTF 宏提供了编译期格式字符串检查。此外，所有数据流线索均来自测试代码，不涉及 curl_mvsprintf 的调用，无实际攻击路径。
- Risk adjustment: 从 High 降至 Low 或 Info，因为缺乏实际可利用的代码路径，仅属于 API 设计层面的潜在风险提示

Review evidence chain:

- 第一轮判断: 扫描器仅基于函数名称（如 curl_mvsprintf）匹配了不安全内存操作规则，但该位置仅为头文件中的函数声明，而非实际执行内存操作的函数定义。此外，curl_mvsprintf 是 curl 内部自定义的格式化输出函数族，其内部实现可能已经包含了安全处理机制，且声明旁已带有 CURL_TEMP_PRINTF 宏进行编译期格式字符串检查，不能仅凭声明判定为缓冲区溢出。
- 第二轮质疑: 第一轮结论正确。扫描器仅基于函数名匹配规则，但该位置仅为头文件中的函数声明，无实际可执行代码。curl_mvsprintf 是 curl 内部自定义函数，其实现可能包含安全机制，且 CURL_TEMP_PRINTF 宏提供了编译期格式字符串检查。此外，数据流线索均来自测试代码，不涉及 curl_mvsprintf 的调用，无实际攻击路径。
- 扫描证据指向的 include/curl/mprintf.h:54 仅为函数声明，无任何可执行的内存操作代码
- curl_mvsprintf 是 curl 库自定义的函数，与标准库 vsprintf 实现不同，其内部实现可能受长度限制
- 代码上下文中存在 CURL_TEMP_PRINTF 宏，表明已启用编译器属性对格式字符串进行静态校验
- 所有数据流线索均来自 tests/ 目录下的测试代码，不涉及 curl_mvsprintf 的调用，无实际攻击路径

Validation plan:

- 在项目源码中搜索 curl_mvsprintf 的实际函数定义（通常在 mprintf.c 中），检查其内部是否对目标 buffer 长度进行了校验
- 检查 curl_mvsprintf 的调用点，确认传入的 buffer 是否有足够大小，以及是否应该使用更安全的带长度限制版本 curl_mvsnprintf

Possible false-positive conditions:

- 仅凭头文件中的函数声明匹配函数名规则，未分析实际函数定义和调用上下文
- 将自定义的格式化函数误认为标准 C 库的不安全函数（如 vsprintf），忽略了其内部可能存在的安全封装
- 数据流线索均来自测试代码，不涉及 curl_mvsprintf，无实际攻击路径
- 仅凭头文件中的函数声明匹配函数名规则，未分析实际函数定义和调用上下文
- 将自定义的格式化函数误认为标准 C 库的不安全函数（如 vsprintf），忽略了其内部可能存在的安全封装
- 数据流线索均来自测试代码，不涉及 curl_mvsprintf，无实际攻击路径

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

- 候选风险位于 `include/curl/mprintf.h:54`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/d131d0146edf_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 3. C/C++ 不安全内存操作函数

- Finding ID: `33b13b685d16`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/asyn-ares.c:471`
- Scanner: rule-based-scanner

```text
callback gets called frequent enough */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/asyn-ares.c:471 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/asyn-ares.c:471 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 代码上下文第472行仅对tvp指针进行解引用并读取结构体成员tv_sec，不涉及任何不安全内存操作函数（如strcpy、sprintf等）或数组越界访问。扫描器可能基于粗糙的规则将指针解引用误报为缓冲区溢出，但实际代码中不存在缓冲区溢出风险。tvp可能为NULL导致的空指针解引用是另一类问题，不属于缓冲区溢出。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.40
- Best path: safe_validation(verification, low)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: 代码上下文第472行仅对tvp指针进行解引用并读取结构体成员tv_sec，不涉及任何不安全内存操作函数（如strcpy、sprintf等）或数组越界访问。扫描器可能基于粗糙的规则将指针解引用误报为缓冲区溢出，但实际代码中不存在缓冲区溢出风险。tvp可能为NULL导致的空指针解引用是另一类问题，不属于缓冲区溢出。
- Risk adjustment: 降级为信息级，当前代码无缓冲区溢出风险，但建议增加空指针检查

Review evidence chain:

- 第一轮判断: 扫描器基于规则匹配到了不安全内存操作函数，但提供的代码上下文中仅包含结构体成员的算术赋值和条件判断，完全不存在任何内存操作函数（如strcpy、sprintf等）或数组越界访问。扫描证据与实际代码严重不符，属于典型的规则误报。
- 第二轮质疑: 第一轮结论正确，但需补充质疑：扫描器可能误将第472行的指针解引用识别为不安全内存操作，但实际代码中仅进行结构体成员读取，无任何内存拷贝或越界。此外，tvp可能为NULL，但这是空指针解引用风险，而非缓冲区溢出。
- 代码第472行 `if(!tvp->tv_sec)` 仅读取结构体成员，无内存拷贝或越界操作
- 扫描器规则可能将指针解引用误匹配为不安全内存操作，但实际代码中无相关函数调用
- tvp来自ares_timeout返回值，若为NULL则存在空指针解引用风险，但此风险与缓冲区溢出无关

Validation plan:

- 使用grep或代码搜索工具确认lib/asyn-ares.c第471行附近是否存在strcpy/sprintf/gets等不安全函数调用，以排除行号偏移
- 检查ares_timeout文档或源码，确认其是否可能返回NULL；若可能，则建议添加NULL检查以防止空指针解引用

Possible false-positive conditions:

- 扫描器将指针解引用误报为不安全内存操作，属于规则粒度太粗
- 实际风险（空指针解引用）与报告类型不匹配，需重新分类
- 扫描器规则过于粗糙，将指针解引用误报为缓冲区溢出
- 实际风险（空指针解引用）与报告类型不匹配，需重新分类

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

- 候选风险位于 `lib/asyn-ares.c:471`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/33b13b685d16_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 4. C/C++ 不安全内存操作函数

- Finding ID: `1d3f6e39d58c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/asyn-ares.c:760`
- Scanner: rule-based-scanner

```text
strcpy(res->hostname, hostname);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/asyn-ares.c:760 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/asyn-ares.c:760 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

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

- 候选风险位于 `lib/asyn-ares.c:760`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/1d3f6e39d58c_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 5. C/C++ 不安全内存操作函数

- Finding ID: `244e8ab867be`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/cf-socket.c:386`
- Scanner: rule-based-scanner

```text
if(getsockopt(sockfd, SOL_SOCKET, SO_SNDBUF, (char *)&curval, &curlen) == 0)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:386 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:386 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/cf-socket.c:386`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/244e8ab867be_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 6. C/C++ 不安全内存操作函数

- Finding ID: `d38c9a0b2570`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/cf-socket.c:616`
- Scanner: rule-based-scanner

```text
if(getsockname(sockfd, (struct sockaddr *) &add, &size) < 0) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:616 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:616 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/cf-socket.c:616`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/d38c9a0b2570_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 7. C/C++ 不安全内存操作函数

- Finding ID: `c4be905511e3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/cf-socket.c:619`
- Scanner: rule-based-scanner

```text
failf(data, "getsockname() failed with errno %d: %s",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:619 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:619 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/cf-socket.c:619`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/c4be905511e3_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 8. C/C++ 不安全内存操作函数

- Finding ID: `ba43e7eb4ffa`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/cf-socket.c:690`
- Scanner: rule-based-scanner

```text
if(0 != getsockopt(sockfd, SOL_SOCKET, SO_ERROR, (void *)&err, &errSize))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:690 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:690 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/cf-socket.c:690`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/ba43e7eb4ffa_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 9. C/C++ 不安全内存操作函数

- Finding ID: `c8328bde3f21`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/cf-socket.c:935`
- Scanner: rule-based-scanner

```text
if(getsockname(ctx->sock, (struct sockaddr*) &ssloc, &slen)) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:935 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:935 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/cf-socket.c:935`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/c8328bde3f21_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 10. C/C++ 不安全内存操作函数

- Finding ID: `ca61ecc63cb2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/cf-socket.c:937`
- Scanner: rule-based-scanner

```text
failf(data, "getsockname() failed with errno %d: %s",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:937 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:937 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/cf-socket.c:937`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/ca61ecc63cb2_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 11. C/C++ 不安全内存操作函数

- Finding ID: `ad8dc832f251`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/connect.c:463`
- Scanner: rule-based-scanner

```text
socket gets a different file descriptor, which can prevent bugs when
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/connect.c:463 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/connect.c:463 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/connect.c:463`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/ad8dc832f251_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 12. C/C++ 不安全内存操作函数

- Finding ID: `3d8c113706a7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/content_encoding.c:893`
- Scanner: rule-based-scanner

```text
strcpy(p, ce->name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/content_encoding.c:893 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/content_encoding.c:893 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/content_encoding.c:893`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/3d8c113706a7_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 13. C/C++ 不安全内存操作函数

- Finding ID: `9ab2d92cc060`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curl_ntlm_core.c:48`
- Scanner: rule-based-scanner

```text
- the same SSL branch gets activated throughout this source
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_ntlm_core.c:48 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_ntlm_core.c:48 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.40 → 0.40 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选风险位于 `lib/curl_ntlm_core.c:48`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/curl/validation/9ab2d92cc060_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 14. C/C++ 不安全内存操作函数

- Finding ID: `75889381b90f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curl_ntlm_wb.c:342`
- Scanner: rule-based-scanner

```text
(void) data;  /* In case it gets unused by nop log macros. */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_ntlm_wb.c:342 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_ntlm_wb.c:342 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. C/C++ 不安全内存操作函数

- Finding ID: `f9a1916791e7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curl_path.c:181`
- Scanner: rule-based-scanner

```text
strcpy(*path, homedir);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_path.c:181 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_path.c:181 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. C/C++ 不安全内存操作函数

- Finding ID: `9e55e6ce4361`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curl_trc.c:98`
- Scanner: rule-based-scanner

```text
strcpy(data->set.errorbuffer, error);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_trc.c:98 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_trc.c:98 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. C/C++ 不安全内存操作函数

- Finding ID: `9a01e57d8b87`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curlx.h:88`
- Scanner: rule-based-scanner

```text
#define curlx_mvsprintf curl_mvsprintf
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curlx.h:88 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curlx.h:88 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. C/C++ 不安全内存操作函数

- Finding ID: `3c3bd0d178e0`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curlx.h:98`
- Scanner: rule-based-scanner

```text
# undef sprintf
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curlx.h:98 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curlx.h:98 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. C/C++ 不安全内存操作函数

- Finding ID: `153f72860eb8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curlx.h:102`
- Scanner: rule-based-scanner

```text
# undef vsprintf
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curlx.h:102 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curlx.h:102 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. C/C++ 不安全内存操作函数

- Finding ID: `98b75b088489`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/curlx.h:109`
- Scanner: rule-based-scanner

```text
# define sprintf curlx_msprintf
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curlx.h:109 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curlx.h:109 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. C/C++ 不安全内存操作函数

- Finding ID: `c8f511d24683`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:270`
- Scanner: rule-based-scanner

```text
if(0 == getsockname(sock, (struct sockaddr *) &add, &size)) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:270 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:270 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. C/C++ 不安全内存操作函数

- Finding ID: `e1263cde7d21`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:978`
- Scanner: rule-based-scanner

```text
strcpy(addr, string_ftpport);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:978 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:978 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. C/C++ 不安全内存操作函数

- Finding ID: `d89af6abce60`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:988`
- Scanner: rule-based-scanner

```text
strcpy(addr, string_ftpport);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:988 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:988 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. C/C++ 不安全内存操作函数

- Finding ID: `9c177883c85e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:1042`
- Scanner: rule-based-scanner

```text
if(getsockname(conn->sock[FIRSTSOCKET], sa, &sslen)) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:1042 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:1042 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. C/C++ 不安全内存操作函数

- Finding ID: `378ecca725c5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:1043`
- Scanner: rule-based-scanner

```text
failf(data, "getsockname() failed: %s",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:1043 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:1043 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. C/C++ 不安全内存操作函数

- Finding ID: `45b5fec8372e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:1124`
- Scanner: rule-based-scanner

```text
if(getsockname(conn->sock[FIRSTSOCKET], sa, &sslen)) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:1124 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:1124 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. C/C++ 不安全内存操作函数

- Finding ID: `418402980e7b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:1125`
- Scanner: rule-based-scanner

```text
failf(data, "getsockname() failed: %s",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:1125 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:1125 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. C/C++ 不安全内存操作函数

- Finding ID: `448f06185ae8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:1154`
- Scanner: rule-based-scanner

```text
if(getsockname(portsock, sa, &sslen)) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:1154 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:1154 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. C/C++ 不安全内存操作函数

- Finding ID: `318408868d34`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:1155`
- Scanner: rule-based-scanner

```text
failf(data, "getsockname() failed: %s",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:1155 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:1155 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. C/C++ 不安全内存操作函数

- Finding ID: `4c8e75a1a180`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.c:3133`
- Scanner: rule-based-scanner

```text
gets called. */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.c:3133 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.c:3133 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. C/C++ 不安全内存操作函数

- Finding ID: `eefa830356d6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ftp.h:157`
- Scanner: rule-based-scanner

```text
should be FALSE when it gets to Curl_ftp_quit() */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.h:157 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.h:157 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. C/C++ 不安全内存操作函数

- Finding ID: `40a9485f8059`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/hostip.c:549`
- Scanner: rule-based-scanner

```text
strcpy(ca->ai_canonname, name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/hostip.c:549 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/hostip.c:549 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. C/C++ 不安全内存操作函数

- Finding ID: `c53b70ddb750`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/hostip.c:586`
- Scanner: rule-based-scanner

```text
strcpy(ca->ai_canonname, name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/hostip.c:586 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/hostip.c:586 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. C/C++ 不安全内存操作函数

- Finding ID: `d579c1bc9309`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/hsts.c:320`
- Scanner: rule-based-scanner

```text
strcpy(e.expire, UNLIMITED);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/hsts.c:320 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/hsts.c:320 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. C/C++ 不安全内存操作函数

- Finding ID: `4ca6d3758dd3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/http_aws_sigv4.c:176`
- Scanner: rule-based-scanner

```text
strcpy(full_host, data->state.aptr.host);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http_aws_sigv4.c:176 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http_aws_sigv4.c:176 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. C/C++ 不安全内存操作函数

- Finding ID: `0d644599c702`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/http_aws_sigv4.c:581`
- Scanner: rule-based-scanner

```text
strcpy(provider1, provider0);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http_aws_sigv4.c:581 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http_aws_sigv4.c:581 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. C/C++ 不安全内存操作函数

- Finding ID: `404982fc2fae`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/imap.c:1490`
- Scanner: rule-based-scanner

```text
strcpy(imapc->resptag, "*");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/imap.c:1490 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/imap.c:1490 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. C/C++ 不安全内存操作函数

- Finding ID: `688c0a509949`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/inet_ntop.c:80`
- Scanner: rule-based-scanner

```text
strcpy(dst, tmp);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/inet_ntop.c:80 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/inet_ntop.c:80 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. C/C++ 不安全内存操作函数

- Finding ID: `00af3f2a558b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/inet_ntop.c:177`
- Scanner: rule-based-scanner

```text
strcpy(dst, tmp);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/inet_ntop.c:177 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/inet_ntop.c:177 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. C/C++ 不安全内存操作函数

- Finding ID: `059af2b816c0`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/krb5.c:86`
- Scanner: rule-based-scanner

```text
strcpy(&s[write_len], "\r\n"); /* append a trailing CRLF */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/krb5.c:86 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/krb5.c:86 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. C/C++ 不安全内存操作函数

- Finding ID: `8ad6dba7da2c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/krb5.c:216`
- Scanner: rule-based-scanner

```text
if(getsockname(conn->sock[FIRSTSOCKET],
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/krb5.c:216 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/krb5.c:216 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. C/C++ 不安全内存操作函数

- Finding ID: `59595b597e06`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/krb5.c:218`
- Scanner: rule-based-scanner

```text
perror("getsockname()");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/krb5.c:218 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/krb5.c:218 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. C/C++ 不安全内存操作函数

- Finding ID: `193a781e1e3e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/krb5.c:727`
- Scanner: rule-based-scanner

```text
strcpy(buffer, buf);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/krb5.c:727 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/krb5.c:727 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. C/C++ 不安全内存操作函数

- Finding ID: `9386e1a16a3b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/mime.c:622`
- Scanner: rule-based-scanner

```text
strcpy(buf, "\x3D\x0D\x0A");    /* "=\r\n" */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mime.c:622 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mime.c:622 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. C/C++ 不安全内存操作函数

- Finding ID: `740b0ea1eeaa`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/mprintf.c:975`
- Scanner: rule-based-scanner

```text
(sprintf)(work, formatbuf, p->data.dnum);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mprintf.c:975 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mprintf.c:975 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. C/C++ 不安全内存操作函数

- Finding ID: `2e141acb83c9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/mprintf.c:1161`
- Scanner: rule-based-scanner

```text
int curl_mvsprintf(char *buffer, const char *format, va_list ap_save)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mprintf.c:1161 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mprintf.c:1161 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. C/C++ 不安全内存操作函数

- Finding ID: `ac42ae6f9170`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/multi.c:1155`
- Scanner: rule-based-scanner

```text
if(!getsockopt(s, SOL_SOCKET, SO_TYPE, (char *)&t, &l) && t == SOCK_STREAM)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multi.c:1155 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multi.c:1155 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. C/C++ 不安全内存操作函数

- Finding ID: `cb2f5bbfad10`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/multi.c:1234`
- Scanner: rule-based-scanner

```text
big, so at 2^29 sockets this value might wrap. When a process gets
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multi.c:1234 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multi.c:1234 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. C/C++ 不安全内存操作函数

- Finding ID: `4875b2e939d5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/progress.c:44`
- Scanner: rule-based-scanner

```text
strcpy(r, "--:--:--");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/progress.c:44 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/progress.c:44 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. C/C++ 不安全内存操作函数

- Finding ID: `1047db95a7b3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/setup-os400.h:134`
- Scanner: rule-based-scanner

```text
#define getsockname             Curl_os400_getsockname
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/setup-os400.h:134 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/setup-os400.h:134 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. C/C++ 不安全内存操作函数

- Finding ID: `5292ea1e5a16`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/smb.c:320`
- Scanner: rule-based-scanner

```text
strcpy(p, (str));                           \
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/smb.c:320 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/smb.c:320 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. C/C++ 不安全内存操作函数

- Finding ID: `5d39a904bc74`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/smb.c:327`
- Scanner: rule-based-scanner

```text
strcpy(p, (str));                           \
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/smb.c:327 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/smb.c:327 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. C/C++ 不安全内存操作函数

- Finding ID: `46bf1d4a64a5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/smb.c:731`
- Scanner: rule-based-scanner

```text
strcpy(msg.bytes, req->path);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/smb.c:731 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/smb.c:731 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. C/C++ 不安全内存操作函数

- Finding ID: `8275ea5724a6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/socketpair.c:108`
- Scanner: rule-based-scanner

```text
if(getsockname(listener, &a.addr, &addrlen) == -1 ||
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/socketpair.c:108 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/socketpair.c:108 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. C/C++ 不安全内存操作函数

- Finding ID: `1b0a8c697605`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/socks.c:43`
- Scanner: rule-based-scanner

```text
#include "multiif.h" /* for getsock macros */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/socks.c:43 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/socks.c:43 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. C/C++ 不安全内存操作函数

- Finding ID: `06eab959d419`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/socks.c:430`
- Scanner: rule-based-scanner

```text
strcpy((char *)socksreq + packetsize, sx->hostname);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/socks.c:430 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/socks.c:430 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. C/C++ 不安全内存操作函数

- Finding ID: `88215eab5e0b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/socks_gssapi.c:71`
- Scanner: rule-based-scanner

```text
strcpy(buf + len, (char *) status_string.value);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/socks_gssapi.c:71 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/socks_gssapi.c:71 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. C/C++ 不安全内存操作函数

- Finding ID: `dc3b5de37c54`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/socks_gssapi.c:80`
- Scanner: rule-based-scanner

```text
strcpy(buf + len, ".\n");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/socks_gssapi.c:80 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/socks_gssapi.c:80 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. C/C++ 不安全内存操作函数

- Finding ID: `7a443a40984b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/socks_gssapi.c:92`
- Scanner: rule-based-scanner

```text
strcpy(buf + len, (char *) status_string.value);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/socks_gssapi.c:92 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/socks_gssapi.c:92 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. C/C++ 不安全内存操作函数

- Finding ID: `6e762b3e212d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/tftp.c:391`
- Scanner: rule-based-scanner

```text
strcpy(buf, option);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/tftp.c:391 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/tftp.c:391 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. C/C++ 不安全内存操作函数

- Finding ID: `edcee63e033f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/tftp.c:493`
- Scanner: rule-based-scanner

```text
strcpy(buf, "0"); /* the destination is large enough */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/tftp.c:493 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/tftp.c:493 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. C/C++ 不安全内存操作函数

- Finding ID: `a86f0b0b323f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/transfer.c:1288`
- Scanner: rule-based-scanner

```text
which means this gets called once for each subsequent redirect etc */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/transfer.c:1288 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/transfer.c:1288 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. C/C++ 不安全内存操作函数

- Finding ID: `a027b9456fca`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/url.c:2089`
- Scanner: rule-based-scanner

```text
strcpy(envp, "_proxy");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/url.c:2089 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/url.c:2089 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. C/C++ 不安全内存操作函数

- Finding ID: `7d95ece38155`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/urlapi.c:612`
- Scanner: rule-based-scanner

```text
strcpy(hostname, norm);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urlapi.c:612 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urlapi.c:612 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. C/C++ 不安全内存操作函数

- Finding ID: `85d47a32f21c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/urldata.h:832`
- Scanner: rule-based-scanner

```text
gets a default */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:832 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:832 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. C/C++ 不安全内存操作函数

- Finding ID: `368900834c39`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/urldata.h:898`
- Scanner: rule-based-scanner

```text
DNS cache and it will not get pruned while locked. It gets unlocked in
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:898 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:898 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. C/C++ 不安全内存操作函数

- Finding ID: `61eb13473f57`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vauth/digest.c:291`
- Scanner: rule-based-scanner

```text
strcpy(realm, "");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vauth/digest.c:291 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vauth/digest.c:291 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. C/C++ 不安全内存操作函数

- Finding ID: `f87c037868bb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vquic/curl_ngtcp2.c:2449`
- Scanner: rule-based-scanner

```text
rv = getsockname(ctx->q.sockfd, (struct sockaddr *)&ctx->q.local_addr,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:2449 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:2449 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. C/C++ 不安全内存操作函数

- Finding ID: `45b2f1a5b496`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vquic/curl_quiche.c:1390`
- Scanner: rule-based-scanner

```text
rv = getsockname(ctx->q.sockfd, (struct sockaddr *)&ctx->q.local_addr,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_quiche.c:1390 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_quiche.c:1390 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. C/C++ 不安全内存操作函数

- Finding ID: `636c8b93e0f4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/bearssl.c:1213`
- Scanner: rule-based-scanner

```text
bearssl_get_select_socks,        /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/bearssl.c:1213 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/bearssl.c:1213 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. C/C++ 不安全内存操作函数

- Finding ID: `14107cb098a9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/gtls.c:593`
- Scanner: rule-based-scanner

```text
strcpy(prioritysrp, prioritylist);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/gtls.c:593 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/gtls.c:593 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. C/C++ 不安全内存操作函数

- Finding ID: `56594830779b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/gtls.c:594`
- Scanner: rule-based-scanner

```text
strcpy(prioritysrp + len, ":" GNUTLS_SRP);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/gtls.c:594 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/gtls.c:594 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. C/C++ 不安全内存操作函数

- Finding ID: `8e3007ce367a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/gtls.c:1663`
- Scanner: rule-based-scanner

```text
Curl_ssl_get_select_socks,              /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/gtls.c:1663 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/gtls.c:1663 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. C/C++ 不安全内存操作函数

- Finding ID: `88e0192fd183`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/mbedtls.c:1274`
- Scanner: rule-based-scanner

```text
Curl_ssl_get_select_socks,                 /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/mbedtls.c:1274 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/mbedtls.c:1274 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. C/C++ 不安全内存操作函数

- Finding ID: `442e09645341`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/openssl.c:786`
- Scanner: rule-based-scanner

```text
NULL,                    /* gets is never called */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/openssl.c:786 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/openssl.c:786 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. C/C++ 不安全内存操作函数

- Finding ID: `20eca8435aa6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/openssl.c:3066`
- Scanner: rule-based-scanner

```text
strcpy(cert_name, "Unknown");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/openssl.c:3066 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/openssl.c:3066 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. C/C++ 不安全内存操作函数

- Finding ID: `cb57f8d26c11`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/openssl.c:3916`
- Scanner: rule-based-scanner

```text
strcpy(error_buffer, "SSL certificate verification failed");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/openssl.c:3916 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/openssl.c:3916 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. C/C++ 不安全内存操作函数

- Finding ID: `3be2ca175536`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/openssl.c:4815`
- Scanner: rule-based-scanner

```text
Curl_ssl_get_select_socks,/* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/openssl.c:4815 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/openssl.c:4815 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. C/C++ 不安全内存操作函数

- Finding ID: `6affefb6abbb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/schannel.c:2822`
- Scanner: rule-based-scanner

```text
Curl_ssl_get_select_socks,         /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/schannel.c:2822 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/schannel.c:2822 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. C/C++ 不安全内存操作函数

- Finding ID: `93a6e09b0970`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/sectransp.c:963`
- Scanner: rule-based-scanner

```text
CF_INLINE CFStringRef getsubject(SecCertificateRef cert)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/sectransp.c:963 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/sectransp.c:963 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. C/C++ 不安全内存操作函数

- Finding ID: `6c0cf1eec73d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/sectransp.c:993`
- Scanner: rule-based-scanner

```text
CFStringRef c = getsubject(cert);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/sectransp.c:993 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/sectransp.c:993 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. C/C++ 不安全内存操作函数

- Finding ID: `b44862bc684c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/sectransp.c:3484`
- Scanner: rule-based-scanner

```text
Curl_ssl_get_select_socks,          /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/sectransp.c:3484 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/sectransp.c:3484 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. C/C++ 不安全内存操作函数

- Finding ID: `54915020502f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/vtls.c:1217`
- Scanner: rule-based-scanner

```text
multissl_get_select_socks,         /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/vtls.c:1217 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/vtls.c:1217 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. C/C++ 不安全内存操作函数

- Finding ID: `d87c750731d2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/vtls.c:1325`
- Scanner: rule-based-scanner

```text
strcpy(buffer, backends);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/vtls.c:1325 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/vtls.c:1325 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. C/C++ 不安全内存操作函数

- Finding ID: `316216cdfaf4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/vtls/wolfssl.c:1396`
- Scanner: rule-based-scanner

```text
Curl_ssl_get_select_socks,                /* getsock */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/wolfssl.c:1396 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/wolfssl.c:1396 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. C/C++ 不安全内存操作函数

- Finding ID: `b07596cfdd04`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `lib/ws.c:581`
- Scanner: rule-based-scanner

```text
strcpy(keyval, randstr);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ws.c:581 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ws.c:581 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. C/C++ 不安全内存操作函数

- Finding ID: `06a99f4be507`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `packages/OS400/os400sys.c:722`
- Scanner: rule-based-scanner

```text
strcpy(cp, cp2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/os400sys.c:722 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/os400sys.c:722 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. C/C++ 不安全内存操作函数

- Finding ID: `666f950edf4a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `packages/OS400/os400sys.c:753`
- Scanner: rule-based-scanner

```text
strcpy(cp, cp2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/os400sys.c:753 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/os400sys.c:753 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. C/C++ 不安全内存操作函数

- Finding ID: `50d9c057aec2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `packages/OS400/os400sys.c:784`
- Scanner: rule-based-scanner

```text
strcpy(cp, cp2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/os400sys.c:784 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/os400sys.c:784 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. C/C++ 不安全内存操作函数

- Finding ID: `4d9d3de00ca5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `packages/OS400/os400sys.c:962`
- Scanner: rule-based-scanner

```text
int retcode = getsockname(sd, (struct sockaddr *) &laddr, &laddrlen);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/os400sys.c:962 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/os400sys.c:962 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. C/C++ 不安全内存操作函数

- Finding ID: `3fc2179ede7d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/tool_dirhie.c:147`
- Scanner: rule-based-scanner

```text
strcpy(dirbuildup, tempdir);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_dirhie.c:147 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_dirhie.c:147 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. C/C++ 不安全内存操作函数

- Finding ID: `7bb6afcaac20`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/tool_getparam.c:658`
- Scanner: rule-based-scanner

```text
strcpy(n, enc);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_getparam.c:658 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_getparam.c:658 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. C/C++ 不安全内存操作函数

- Finding ID: `fb9d754563a6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/tool_main.c:119`
- Scanner: rule-based-scanner

```text
strcpy(fname, env);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_main.c:119 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_main.c:119 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 94. C/C++ 不安全内存操作函数

- Finding ID: `7c3768f9feb8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/tool_progress.c:113`
- Scanner: rule-based-scanner

```text
strcpy(r, "--:--:--");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_progress.c:113 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_progress.c:113 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 95. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `a4128316b1d6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/awslc.yml:63`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/awslc.yml:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/awslc.yml:63 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 96. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `1d787cc40d1c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/awslc.yml:83`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/awslc.yml:83 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/awslc.yml:83 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 97. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d87bdccd011a`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/awslc.yml:122`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/awslc.yml:122 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/awslc.yml:122 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 98. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3c988380a979`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/awslc.yml:142`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/awslc.yml:142 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/awslc.yml:142 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 99. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `53470007abd2`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:54`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:54 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:54 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 100. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d0ad57dd3e14`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:58`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:58 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 101. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `bb77a6378710`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:66`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:66 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:66 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 102. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `af428b6061d8`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:80`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/codeql-analysis.yml:80 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 103. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `096ddffa5f55`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/hacktoberfest-accepted.yml:29`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/hacktoberfest-accepted.yml:29 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/hacktoberfest-accepted.yml:29 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 104. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `64a552088dc4`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/label.yml:24`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/label.yml:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/label.yml:24 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 105. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `19d92b0ffab9`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linkcheck.yml:33`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linkcheck.yml:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linkcheck.yml:33 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 106. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `df6ed51cf948`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linkcheck.yml:34`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linkcheck.yml:34 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linkcheck.yml:34 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 107. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5293583ef426`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:180`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:180 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:180 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 108. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `f4e52fb42d03`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:194`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:194 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:194 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 109. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `32d11f730c8b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:215`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:215 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:215 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 110. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0d1cbfb07e8b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:234`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:234 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:234 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 111. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `501683d75359`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:251`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:251 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:251 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 112. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `2a3c1258f41d`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:269`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:269 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:269 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 113. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `bcfac5c5dc4e`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:287`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:287 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:287 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 114. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `a9a8bdffbf85`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:314`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:314 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:314 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 115. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `53d966f58b4b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux.yml:356`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux.yml:356 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux.yml:356 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 116. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `2e7b0dfd4c88`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/linux32.yml:70`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/linux32.yml:70 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/linux32.yml:70 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 117. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5e2e44f44d2b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/macos.yml:167`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/macos.yml:167 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/macos.yml:167 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 118. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `e104e9373d3c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/macos.yml:233`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/macos.yml:233 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/macos.yml:233 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 119. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5d1d3517125c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ngtcp2-linux.yml:97`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ngtcp2-linux.yml:97 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ngtcp2-linux.yml:97 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 120. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9e6bd724079a`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ngtcp2-linux.yml:121`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ngtcp2-linux.yml:121 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ngtcp2-linux.yml:121 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 121. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c64cf3280a03`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ngtcp2-linux.yml:149`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ngtcp2-linux.yml:149 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ngtcp2-linux.yml:149 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 122. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ec937f1a9e70`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ngtcp2-linux.yml:175`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ngtcp2-linux.yml:175 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ngtcp2-linux.yml:175 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 123. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `8be1d09b7792`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ngtcp2-linux.yml:217`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ngtcp2-linux.yml:217 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ngtcp2-linux.yml:217 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 124. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `437f7131f8b8`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ngtcp2-linux.yml:240`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ngtcp2-linux.yml:240 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/ngtcp2-linux.yml:240 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 125. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `24b36d2f6926`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/proselint.yml:32`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/proselint.yml:32 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/proselint.yml:32 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 126. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `63dee35f08c6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/quiche-linux.yml:84`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/quiche-linux.yml:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/quiche-linux.yml:84 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 127. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3ee9d3a9ed7e`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/quiche-linux.yml:128`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/quiche-linux.yml:128 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/quiche-linux.yml:128 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 128. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5dceb99f2b8c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/quiche-linux.yml:156`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/quiche-linux.yml:156 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/quiche-linux.yml:156 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 129. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `812499cf9a4f`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/quiche-linux.yml:179`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/quiche-linux.yml:179 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/quiche-linux.yml:179 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 130. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `fa2bba41a335`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/reuse.yml:27`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/reuse.yml:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/reuse.yml:27 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 131. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0dc455e1082f`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/reuse.yml:29`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/reuse.yml:29 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/reuse.yml:29 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 132. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `19171855233b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/spellcheck.yml:34`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/spellcheck.yml:34 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/spellcheck.yml:34 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 133. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `cbef90277252`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/spellcheck.yml:64`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/spellcheck.yml:64 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/spellcheck.yml:64 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 134. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c60f6924aac6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/torture.yml:75`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/torture.yml:75 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/torture.yml:75 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 135. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `b4b44804801b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/wolfssl.yml:85`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/wolfssl.yml:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/wolfssl.yml:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 136. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `f7304ec76ab0`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `packages/OS400/initscript.sh:144`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | packages/OS400/initscript.sh:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | packages/OS400/initscript.sh:144 |
| semgrep | risky_sink | Supported | low | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 137. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `26962088eca5`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `packages/OS400/initscript.sh:147`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | packages/OS400/initscript.sh:147 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | packages/OS400/initscript.sh:147 |
| semgrep | risky_sink | Supported | low | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 138. The special variable IFS affects how splitting takes place when expanding unquoted variables. Don't set it globally. Prefer a dedicated utility such as 'cut' or 'awk' if you need to split input data. If you must use 'read', set IFS locally using e.g. 'IFS="," read -a my_array'.

- Finding ID: `7b3d008d427a`
- Category: CWE-20: Improper Input Validation
- Severity: Medium
- Confidence: Medium
- Location: `packages/OS400/initscript.sh:158`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | packages/OS400/initscript.sh:158 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | packages/OS400/initscript.sh:158 |
| semgrep | risky_sink | Supported | low | Semgrep rule `bash.lang.security.ifs-tampering.ifs-tampering` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 139. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `b552d8efaeac`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_dirhie.c:122`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_dirhie.c:122 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：read(read)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_dirhie.c:122 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 140. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `b2917be564eb`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_dirhie.c:126`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_dirhie.c:126 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：read(read)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_dirhie.c:126 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 141. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `fe5a0976c7a7`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_getparam.c:698`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_getparam.c:698 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_getparam.c:698 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 142. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `cd3d6f26330f`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_getparam.c:733`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_getparam.c:733 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_getparam.c:733 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 143. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `86339d8696c7`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_getparam.c:2210`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_getparam.c:2210 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_getparam.c:2210 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 144. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `708d518c8506`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_getparam.c:2218`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_getparam.c:2218 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_getparam.c:2218 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 145. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `9c09f262412a`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_paramhlp.c:365`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_paramhlp.c:365 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：read(read)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_paramhlp.c:365 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 146. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `ce3f5b002c9f`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/tool_paramhlp.c:367`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/tool_paramhlp.c:367 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：read(read)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/tool_paramhlp.c:367 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 147. 整数运算可能溢出

- Finding ID: `18052b6a4c1c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:188`
- Scanner: rule-based-scanner

```text
long namelength;                  /* length of name length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:188 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:188 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 148. 整数运算可能溢出

- Finding ID: `78bc66da2c3d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:190`
- Scanner: rule-based-scanner

```text
long contentslength;              /* length of contents field, see also
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:190 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:190 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 149. 整数运算可能溢出

- Finding ID: `7c0cc5bd1d6c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:193`
- Scanner: rule-based-scanner

```text
long bufferlength;                /* length of buffer field */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:193 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:193 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 150. 整数运算可能溢出

- Finding ID: `c00529267371`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:199`
- Scanner: rule-based-scanner

```text
long flags;                       /* as defined below */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:199 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:199 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 151. 整数运算可能溢出

- Finding ID: `22a5ee75fa9b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:429`
- Scanner: rule-based-scanner

```text
unsigned int addrlen; /* addrlen was a socklen_t type before 7.18.0 but it
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:429 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:429 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 152. 整数运算可能溢出

- Finding ID: `64f99fb62078`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:1016`
- Scanner: rule-based-scanner

```text
size_t index; /* the provided entry's "index" or count */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:1016 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:1016 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 153. 整数运算可能溢出

- Finding ID: `af8ec80c1019`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:1017`
- Scanner: rule-based-scanner

```text
size_t total; /* total number of entries to save */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:1017 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:1017 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 154. 整数运算可能溢出

- Finding ID: `142f0bd8b0e0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:2830`
- Scanner: rule-based-scanner

```text
int num_of_certs;             /* number of certificates with information */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:2830 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:2830 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 155. 整数运算可能溢出

- Finding ID: `1379f101633c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:3064`
- Scanner: rule-based-scanner

```text
unsigned int version_num; /* LIBCURL_VERSION_NUM */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:3064 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:3064 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 156. 整数运算可能溢出

- Finding ID: `bd93ee27d83b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:3066`
- Scanner: rule-based-scanner

```text
int features;             /* bitmask, see defines below */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:3066 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:3066 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 157. 整数运算可能溢出

- Finding ID: `35a56b22b609`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:3068`
- Scanner: rule-based-scanner

```text
long ssl_version_num;     /* not used anymore, always 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:3068 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:3068 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 158. 整数运算可能溢出

- Finding ID: `2c56e86b20fb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:3088`
- Scanner: rule-based-scanner

```text
unsigned int brotli_ver_num; /* Numeric Brotli version
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:3088 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:3088 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 159. 整数运算可能溢出

- Finding ID: `fed4eead2de3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:3093`
- Scanner: rule-based-scanner

```text
unsigned int nghttp2_ver_num; /* Numeric nghttp2 version
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:3093 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:3093 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 160. 整数运算可能溢出

- Finding ID: `a572ffb019ae`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/curl.h:3106`
- Scanner: rule-based-scanner

```text
unsigned int zstd_ver_num; /* Numeric Zstd version
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/curl.h:3106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/curl.h:3106 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 161. 整数运算可能溢出

- Finding ID: `f6aea95e6596`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/easy.h:37`
- Scanner: rule-based-scanner

```text
unsigned int flags; /* bit 0 is defined, the rest are reserved and should be
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/easy.h:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/easy.h:37 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 162. 整数运算可能溢出

- Finding ID: `f06c03cab592`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/header.h:34`
- Scanner: rule-based-scanner

```text
size_t amount; /* number of headers using this name  */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/header.h:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/header.h:34 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 163. 整数运算可能溢出

- Finding ID: `ddb2feee70a7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/header.h:36`
- Scanner: rule-based-scanner

```text
unsigned int origin; /* see bits below */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/header.h:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/header.h:36 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 164. 整数运算可能溢出

- Finding ID: `736fc1e5d4ea`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/websockets.h:32`
- Scanner: rule-based-scanner

```text
int age;              /* zero */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/websockets.h:32 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/websockets.h:32 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 165. 整数运算可能溢出

- Finding ID: `b175a7ab9c99`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/websockets.h:33`
- Scanner: rule-based-scanner

```text
int flags;            /* See the CURLWS_* defines */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/websockets.h:33 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/websockets.h:33 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 166. 整数运算可能溢出

- Finding ID: `7ef8bebf783c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/curl/websockets.h:36`
- Scanner: rule-based-scanner

```text
size_t len;           /* size of the current data chunk */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/curl/websockets.h:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | include/curl/websockets.h:36 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 167. 整数运算可能溢出

- Finding ID: `c6078fd37b7a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/altsvc.h:57`
- Scanner: rule-based-scanner

```text
long flags; /* the publicly set bitmask */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/altsvc.h:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/altsvc.h:57 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 168. 整数运算可能溢出

- Finding ID: `cd13c8f6d2bb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/asyn-ares.c:102`
- Scanner: rule-based-scanner

```text
int num_pending; /* number of outstanding c-ares requests */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/asyn-ares.c:102 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/asyn-ares.c:102 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 169. 整数运算可能溢出

- Finding ID: `383741242352`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.c:99`
- Scanner: rule-based-scanner

```text
size_t n = chunk->dlen - chunk->w_offset; /* free amount */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.c:99 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.c:99 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 170. 整数运算可能溢出

- Finding ID: `1f47e0e6a40a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:37`
- Scanner: rule-based-scanner

```text
size_t dlen;             /* the amount of allocated x.data[] */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:37 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 171. 整数运算可能溢出

- Finding ID: `9bcc9ccc0140`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:38`
- Scanner: rule-based-scanner

```text
size_t r_offset;         /* first unread bytes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:38 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 172. 整数运算可能溢出

- Finding ID: `9aa4172e822f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:39`
- Scanner: rule-based-scanner

```text
size_t w_offset;         /* one after last written byte */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:39 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 173. 整数运算可能溢出

- Finding ID: `25104d0ab9d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:55`
- Scanner: rule-based-scanner

```text
size_t chunk_size;        /* the size of chunks in this pool */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:55 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:55 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 174. 整数运算可能溢出

- Finding ID: `8bde689ef8a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:56`
- Scanner: rule-based-scanner

```text
size_t spare_count;       /* current number of spare chunks in list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:56 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 175. 整数运算可能溢出

- Finding ID: `43d9194b0edc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:57`
- Scanner: rule-based-scanner

```text
size_t spare_max;         /* max number of spares to keep */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:57 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 176. 整数运算可能溢出

- Finding ID: `4b65f03fec9c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:99`
- Scanner: rule-based-scanner

```text
size_t chunk_count;           /* current number of chunks in `head+spare` */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:99 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:99 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 177. 整数运算可能溢出

- Finding ID: `db658f0d214b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:100`
- Scanner: rule-based-scanner

```text
size_t max_chunks;            /* max `head` chunks to use */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:100 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:100 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 178. 整数运算可能溢出

- Finding ID: `68c641517699`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:101`
- Scanner: rule-based-scanner

```text
size_t chunk_size;            /* size of chunks to manage */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:101 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:101 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 179. 整数运算可能溢出

- Finding ID: `f61a884f012d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufq.h:102`
- Scanner: rule-based-scanner

```text
int opts;                     /* options for handling queue, see below */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufq.h:102 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufq.h:102 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 180. 整数运算可能溢出

- Finding ID: `8b9c0e153d87`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufref.h:33`
- Scanner: rule-based-scanner

```text
size_t len;                   /* The data size in bytes. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufref.h:33 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufref.h:33 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 181. 整数运算可能溢出

- Finding ID: `1fcdf9cff4ca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/bufref.h:35`
- Scanner: rule-based-scanner

```text
int signature;                /* Detect API use mistakes. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/bufref.h:35 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/bufref.h:35 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 182. 整数运算可能溢出

- Finding ID: `f9b07c412420`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cf-socket.c:774`
- Scanner: rule-based-scanner

```text
int r_port;                        /* remote port number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:774 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:774 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 183. 整数运算可能溢出

- Finding ID: `fca49222812e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cf-socket.c:776`
- Scanner: rule-based-scanner

```text
int l_port;                        /* local port number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:776 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:776 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 184. 整数运算可能溢出

- Finding ID: `b035677ab581`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cf-socket.c:780`
- Scanner: rule-based-scanner

```text
int error;                         /* errno of last failure or 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:780 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:780 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 185. 整数运算可能溢出

- Finding ID: `21436ec9ee1b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cf-socket.c:782`
- Scanner: rule-based-scanner

```text
int wblock_percent;                /* percent of writes doing EAGAIN */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:782 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:782 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 186. 整数运算可能溢出

- Finding ID: `a8841efddc83`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cf-socket.c:783`
- Scanner: rule-based-scanner

```text
int wpartial_percent;              /* percent of bytes written in send */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cf-socket.c:783 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cf-socket.c:783 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 187. 整数运算可能溢出

- Finding ID: `9c170f699b74`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cfilters.h:168`
- Scanner: rule-based-scanner

```text
int flags;                              /* flags of filter type */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cfilters.h:168 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cfilters.h:168 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 188. 整数运算可能溢出

- Finding ID: `7ea7b16080d0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cfilters.h:169`
- Scanner: rule-based-scanner

```text
int log_level;                          /* log level for such filters */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cfilters.h:169 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cfilters.h:169 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 189. 整数运算可能溢出

- Finding ID: `49c897fbd595`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cfilters.h:190`
- Scanner: rule-based-scanner

```text
int sockindex;                 /* the index the filter is installed at */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cfilters.h:190 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cfilters.h:190 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 190. 整数运算可能溢出

- Finding ID: `6fcb0e508d3f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/conncache.h:82`
- Scanner: rule-based-scanner

```text
int multiuse;                 /* supports multi-use */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/conncache.h:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/conncache.h:82 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 191. 整数运算可能溢出

- Finding ID: `a25ddcb1c383`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/conncache.h:83`
- Scanner: rule-based-scanner

```text
size_t num_connections;       /* Number of connections in the bundle */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/conncache.h:83 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/conncache.h:83 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 192. 整数运算可能溢出

- Finding ID: `efd1fb76141a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/connect.c:352`
- Scanner: rule-based-scanner

```text
int ai_family;                     /* matching address family only */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/connect.c:352 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/connect.c:352 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 193. 整数运算可能溢出

- Finding ID: `041188333061`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/content_encoding.c:201`
- Scanner: rule-based-scanner

```text
int status;                   /* zlib status */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/content_encoding.c:201 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/content_encoding.c:201 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 194. 整数运算可能溢出

- Finding ID: `9eab910e6956`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/content_encoding.h:31`
- Scanner: rule-based-scanner

```text
unsigned int order; /* Ordering within writer stack. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/content_encoding.h:31 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/content_encoding.h:31 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 195. 整数运算可能溢出

- Finding ID: `4e5848254567`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cookie.c:837`
- Scanner: rule-based-scanner

```text
size_t pathlen = (endslash-path + 1); /* include end slash */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cookie.c:837 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cookie.c:837 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 196. 整数运算可能溢出

- Finding ID: `8bc149443885`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cookie.h:48`
- Scanner: rule-based-scanner

```text
int creationtime;  /* time when the cookie was written */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cookie.h:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cookie.h:48 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 197. 整数运算可能溢出

- Finding ID: `2c5cd610cfef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cookie.h:65`
- Scanner: rule-based-scanner

```text
long numcookies; /* number of cookies in the "jar" */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cookie.h:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cookie.h:65 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 198. 整数运算可能溢出

- Finding ID: `3d48d47736af`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/cookie.h:68`
- Scanner: rule-based-scanner

```text
int lastct;      /* last creation-time used in the jar */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/cookie.h:68 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/cookie.h:68 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 199. 整数运算可能溢出

- Finding ID: `62769a3f6cf6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_addrinfo.c:277`
- Scanner: rule-based-scanner

```text
size_t namelen = strlen(he->h_name) + 1; /* include null-terminator */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_addrinfo.c:277 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_addrinfo.c:277 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 200. 整数运算可能溢出

- Finding ID: `c5b55330f987`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_hmac.h:47`
- Scanner: rule-based-scanner

```text
unsigned int          hmac_ctxtsize;  /* Context structure size. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_hmac.h:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_hmac.h:47 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 201. 整数运算可能溢出

- Finding ID: `5e3246d80d4b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_hmac.h:48`
- Scanner: rule-based-scanner

```text
unsigned int          hmac_maxkeylen; /* Maximum key length (bytes). */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_hmac.h:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_hmac.h:48 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 202. 整数运算可能溢出

- Finding ID: `78e321405ecd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_hmac.h:49`
- Scanner: rule-based-scanner

```text
unsigned int          hmac_resultlen; /* Result length (bytes). */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_hmac.h:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_hmac.h:49 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 203. 整数运算可能溢出

- Finding ID: `92da9182e8be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_md5.h:44`
- Scanner: rule-based-scanner

```text
unsigned int           md5_ctxtsize;  /* Context structure size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_md5.h:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_md5.h:44 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 204. 整数运算可能溢出

- Finding ID: `ac1bb3c8a3a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_md5.h:45`
- Scanner: rule-based-scanner

```text
unsigned int           md5_resultlen; /* Result length (bytes) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_md5.h:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_md5.h:45 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 205. 整数运算可能溢出

- Finding ID: `c31ffef04ae6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_ntlm_core.c:425`
- Scanner: rule-based-scanner

```text
pw = len ? malloc(len * 2) : (unsigned char *)strdup("");
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_ntlm_core.c:425 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_ntlm_core.c:425 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 206. 整数运算可能溢出

- Finding ID: `992d1cd40a27`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_rtmp.c:44`
- Scanner: rule-based-scanner

```text
#define SET_RCVTIMEO(tv,s)   int tv = s*1000
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_rtmp.c:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_rtmp.c:44 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 207. 整数运算可能溢出

- Finding ID: `7dd55bd6e303`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_rtmp.c:46`
- Scanner: rule-based-scanner

```text
#define SET_RCVTIMEO(tv,s)   int tv = s*1000
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_rtmp.c:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_rtmp.c:46 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 208. 整数运算可能溢出

- Finding ID: `ff2acee16b1c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_sasl.c:63`
- Scanner: rule-based-scanner

```text
size_t         len;   /* Name length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_sasl.c:63 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_sasl.c:63 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 209. 整数运算可能溢出

- Finding ID: `f32128232db1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_sasl.h:110`
- Scanner: rule-based-scanner

```text
size_t maxirlen;         /* Maximum initial response + mechanism length,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_sasl.h:110 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_sasl.h:110 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 210. 整数运算可能溢出

- Finding ID: `2752d1687a27`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_sasl.h:114`
- Scanner: rule-based-scanner

```text
int contcode;            /* Code to receive when continuation is expected */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_sasl.h:114 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_sasl.h:114 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 211. 整数运算可能溢出

- Finding ID: `e7fcde2798eb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_sasl.h:115`
- Scanner: rule-based-scanner

```text
int finalcode;           /* Code to receive upon authentication success */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_sasl.h:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_sasl.h:115 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 212. 整数运算可能溢出

- Finding ID: `8d17be9c38be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_threads.c:93`
- Scanner: rule-based-scanner

```text
int ret = (pthread_join(**hnd, NULL) == 0);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_threads.c:93 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_threads.c:93 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 213. 整数运算可能溢出

- Finding ID: `6366d759405d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_threads.c:143`
- Scanner: rule-based-scanner

```text
int ret = (WaitForSingleObject(*hnd, INFINITE) == WAIT_OBJECT_0);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_threads.c:143 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_threads.c:143 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 214. 整数运算可能溢出

- Finding ID: `e1c89ee5ede5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/curl_threads.c:145`
- Scanner: rule-based-scanner

```text
int ret = (WaitForSingleObjectEx(*hnd, INFINITE, FALSE) == WAIT_OBJECT_0);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/curl_threads.c:145 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/curl_threads.c:145 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 215. 整数运算可能溢出

- Finding ID: `7a15f0fb8b1c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/doh.c:176`
- Scanner: rule-based-scanner

```text
size_t realsize = size * nmemb;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/doh.c:176 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/doh.c:176 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 216. 整数运算可能溢出

- Finding ID: `eb03050f125d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/doh.c:495`
- Scanner: rule-based-scanner

```text
unsigned int loop = 128; /* a valid DNS name can never loop this much */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/doh.c:495 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/doh.c:495 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 217. 整数运算可能溢出

- Finding ID: `13cdbff6a0d8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/doh.c:797`
- Scanner: rule-based-scanner

```text
size_t hostlen = strlen(hostname) + 1; /* include null-terminator */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/doh.c:797 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/doh.c:797 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 218. 整数运算可能溢出

- Finding ID: `794092a4b35b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/doh.h:69`
- Scanner: rule-based-scanner

```text
unsigned int pending; /* still outstanding requests */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/doh.h:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/doh.h:69 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 219. 整数运算可能溢出

- Finding ID: `863df8641b3e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynbuf.c:72`
- Scanner: rule-based-scanner

```text
size_t fit = len + indx + 1; /* new string + old string + zero byte */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynbuf.c:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynbuf.c:72 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 220. 整数运算可能溢出

- Finding ID: `a2b4a3018ec9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynbuf.h:49`
- Scanner: rule-based-scanner

```text
size_t leng;   /* number of bytes *EXCLUDING* the null-terminator */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynbuf.h:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynbuf.h:49 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 221. 整数运算可能溢出

- Finding ID: `19750d28b965`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynbuf.h:50`
- Scanner: rule-based-scanner

```text
size_t allc;   /* size of the current allocation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynbuf.h:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynbuf.h:50 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 222. 整数运算可能溢出

- Finding ID: `c6375e5b36c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynbuf.h:51`
- Scanner: rule-based-scanner

```text
size_t toobig; /* size limit for the buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynbuf.h:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynbuf.h:51 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 223. 整数运算可能溢出

- Finding ID: `c9d3347994ac`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynbuf.h:53`
- Scanner: rule-based-scanner

```text
int init;     /* detect API usage mistakes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynbuf.h:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynbuf.h:53 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 224. 整数运算可能溢出

- Finding ID: `28e38ee3506d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynhds.h:46`
- Scanner: rule-based-scanner

```text
size_t hds_len;   /* number of entries in hds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynhds.h:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynhds.h:46 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 225. 整数运算可能溢出

- Finding ID: `ee9ff4100b6d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynhds.h:47`
- Scanner: rule-based-scanner

```text
size_t hds_allc;  /* size of hds allocation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynhds.h:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynhds.h:47 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 226. 整数运算可能溢出

- Finding ID: `65632d842378`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynhds.h:48`
- Scanner: rule-based-scanner

```text
size_t max_entries;   /* size limit number of entries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynhds.h:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynhds.h:48 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 227. 整数运算可能溢出

- Finding ID: `985120cfe7ad`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynhds.h:49`
- Scanner: rule-based-scanner

```text
size_t strs_len; /* length of all strings */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynhds.h:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynhds.h:49 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 228. 整数运算可能溢出

- Finding ID: `4ac53182de6e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/dynhds.h:50`
- Scanner: rule-based-scanner

```text
size_t max_strs_size; /* max length of all strings */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/dynhds.h:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/dynhds.h:50 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 229. 整数运算可能溢出

- Finding ID: `a89d4134f637`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/easy.c:396`
- Scanner: rule-based-scanner

```text
long ms;              /* timeout, run the timeout function when reached */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/easy.c:396 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/easy.c:396 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 230. 整数运算可能溢出

- Finding ID: `354161445f16`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/easy.c:398`
- Scanner: rule-based-scanner

```text
int num_sockets;      /* number of nodes in the monitor list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/easy.c:398 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/easy.c:398 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 231. 整数运算可能溢出

- Finding ID: `17f0f6dc41fe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/easy.c:400`
- Scanner: rule-based-scanner

```text
int running_handles;  /* store the returned number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/easy.c:400 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/easy.c:400 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 232. 整数运算可能溢出

- Finding ID: `72f7dd79fd36`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/easy.c:612`
- Scanner: rule-based-scanner

```text
int act = poll2cselect(fds[i].revents); /* convert */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/easy.c:612 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/easy.c:612 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 233. 整数运算可能溢出

- Finding ID: `17068a7cf4f6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/file.h:35`
- Scanner: rule-based-scanner

```text
int fd;     /* open file descriptor to read from! */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/file.h:35 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/file.h:35 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 234. 整数运算可能溢出

- Finding ID: `1665fa4f5441`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftp.h:137`
- Scanner: rule-based-scanner

```text
int dirdepth;  /* number of entries used in the 'dirs' array */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.h:137 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.h:137 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 235. 整数运算可能溢出

- Finding ID: `aa1c3eb220c1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftp.h:138`
- Scanner: rule-based-scanner

```text
int cwdcount;     /* number of CWD commands issued */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.h:138 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.h:138 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 236. 整数运算可能溢出

- Finding ID: `7b59f1753151`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftp.h:139`
- Scanner: rule-based-scanner

```text
int count1; /* general purpose counter for the state machine */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.h:139 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.h:139 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 237. 整数运算可能溢出

- Finding ID: `5fefe13b5053`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftp.h:140`
- Scanner: rule-based-scanner

```text
int count2; /* general purpose counter for the state machine */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.h:140 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.h:140 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 238. 整数运算可能溢出

- Finding ID: `5750318e7727`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftp.h:141`
- Scanner: rule-based-scanner

```text
int count3; /* general purpose counter for the state machine */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftp.h:141 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftp.h:141 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 239. 整数运算可能溢出

- Finding ID: `93725b2bc7c3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftplistparser.c:370`
- Scanner: rule-based-scanner

```text
size_t bufflen = size*nmemb;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftplistparser.c:370 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftplistparser.c:370 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 240. 整数运算可能溢出

- Finding ID: `930ac77eb1c7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ftplistparser.c:395`
- Scanner: rule-based-scanner

```text
size_t len; /* number of bytes of data in the dynbuf */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ftplistparser.c:395 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ftplistparser.c:395 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 241. 整数运算可能溢出

- Finding ID: `e4f4b01ae387`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/headers.c:227`
- Scanner: rule-based-scanner

```text
size_t olen; /* length of the old value */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/headers.c:227 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/headers.c:227 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 242. 整数运算可能溢出

- Finding ID: `bfe59aa827ff`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/headers.c:228`
- Scanner: rule-based-scanner

```text
size_t oalloc; /* length of the old name + value + separator */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/headers.c:228 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/headers.c:228 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 243. 整数运算可能溢出

- Finding ID: `ca4148fdd3e9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/headers.c:283`
- Scanner: rule-based-scanner

```text
size_t hlen; /* length of the incoming header */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/headers.c:283 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/headers.c:283 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 244. 整数运算可能溢出

- Finding ID: `868639ae27e1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/headers.h:34`
- Scanner: rule-based-scanner

```text
int request; /* 0 is the first request, then 1.. 2.. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/headers.h:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/headers.h:34 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 245. 整数运算可能溢出

- Finding ID: `f8d29c3463aa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/hostip.c:409`
- Scanner: rule-based-scanner

```text
const int num_addrs = num_addresses(*addr);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/hostip.c:409 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/hostip.c:409 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 246. 整数运算可能溢出

- Finding ID: `4e1f09074d56`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/hostip.c:419`
- Scanner: rule-based-scanner

```text
const size_t rnd_size = num_addrs * sizeof(*rnd);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/hostip.c:419 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/hostip.c:419 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 247. 整数运算可能溢出

- Finding ID: `84ccbd88b06d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http.c:1250`
- Scanner: rule-based-scanner

```text
size_t fullsize = size * nitems;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http.c:1250 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http.c:1250 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 248. 整数运算可能溢出

- Finding ID: `ff64e58de8f6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http.c:1773`
- Scanner: rule-based-scanner

```text
int numlists = 1; /* by default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http.c:1773 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http.c:1773 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 249. 整数运算可能溢出

- Finding ID: `6d9fba8b399e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http.c:1920`
- Scanner: rule-based-scanner

```text
int numlists = 1; /* by default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http.c:1920 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http.c:1920 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 250. 整数运算可能溢出

- Finding ID: `88ca12529cda`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http.c:2878`
- Scanner: rule-based-scanner

```text
size_t clen = 8; /* hold the size of the generated Cookie: header */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http.c:2878 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http.c:2878 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 251. 整数运算可能溢出

- Finding ID: `b234cf64749b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:132`
- Scanner: rule-based-scanner

```text
size_t drain_total; /* sum of all stream's UrlState drain */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:132 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:132 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 252. 整数运算可能溢出

- Finding ID: `0f0df4f0f5d6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:181`
- Scanner: rule-based-scanner

```text
size_t resp_hds_len; /* amount of response header bytes in recvbuf */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:181 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:181 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 253. 整数运算可能溢出

- Finding ID: `7e9b8f36b782`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:186`
- Scanner: rule-based-scanner

```text
size_t push_headers_used;  /* number of entries filled in */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:186 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:186 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 254. 整数运算可能溢出

- Finding ID: `1c4db5d9edaa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:187`
- Scanner: rule-based-scanner

```text
size_t push_headers_alloc; /* number of entries allocated */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:187 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:187 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 255. 整数运算可能溢出

- Finding ID: `9fe1883abdf8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:189`
- Scanner: rule-based-scanner

```text
int status_code; /* HTTP response status code */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:189 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:189 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 256. 整数运算可能溢出

- Finding ID: `cb3836f25d72`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:455`
- Scanner: rule-based-scanner

```text
size_t  binlen; /* length of the binsettings data */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:455 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:455 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 257. 整数运算可能溢出

- Finding ID: `e3bcfb6523c8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:858`
- Scanner: rule-based-scanner

```text
int rv; /* one of the CURL_PUSH_* defines */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:858 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:858 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 258. 整数运算可能溢出

- Finding ID: `f1af8764fa97`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/http2.c:1624`
- Scanner: rule-based-scanner

```text
size_t  binlen; /* length of the binsettings data */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/http2.c:1624 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/http2.c:1624 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 259. 整数运算可能溢出

- Finding ID: `e1ba5af20b80`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/inet_pton.c:115`
- Scanner: rule-based-scanner

```text
unsigned int val = *tp * 10 + (unsigned int)(pch - digits);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/inet_pton.c:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/inet_pton.c:115 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 260. 整数运算可能溢出

- Finding ID: `9c013d288a7e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/krb5.c:752`
- Scanner: rule-based-scanner

```text
unsigned int buffer_size = 1 << 20; /* 1048576 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/krb5.c:752 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/krb5.c:752 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 261. 整数运算可能溢出

- Finding ID: `ac419b755c35`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ldap.c:117`
- Scanner: rule-based-scanner

```text
size_t    lud_attrs_dups; /* how many were dup'ed, this field is not in the
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ldap.c:117 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ldap.c:117 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 262. 整数运算可能溢出

- Finding ID: `b7ef0db8eb70`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/memdebug.c:62`
- Scanner: rule-based-scanner

```text
static long memsize = 0;  /* set number of mallocs allowed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/memdebug.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/memdebug.c:62 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 263. 整数运算可能溢出

- Finding ID: `f4f090b01190`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mime.h:84`
- Scanner: rule-based-scanner

```text
size_t         pos;           /* Position on output line. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mime.h:84 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mime.h:84 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 264. 整数运算可能溢出

- Finding ID: `4b2cf83e53b6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mime.h:85`
- Scanner: rule-based-scanner

```text
size_t         bufbeg;        /* Next data index in input buffer. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mime.h:85 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mime.h:85 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 265. 整数运算可能溢出

- Finding ID: `f811fb99fc45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mime.h:86`
- Scanner: rule-based-scanner

```text
size_t         bufend;        /* First unused byte index in input buffer. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mime.h:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mime.h:86 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 266. 整数运算可能溢出

- Finding ID: `ce5b182b3621`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mime.h:114`
- Scanner: rule-based-scanner

```text
unsigned int flags;              /* Flags. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mime.h:114 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mime.h:114 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 267. 整数运算可能溢出

- Finding ID: `4379ae6bc856`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mime.h:130`
- Scanner: rule-based-scanner

```text
size_t lastreadstatus;           /* Last read callback returned status. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mime.h:130 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mime.h:130 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 268. 整数运算可能溢出

- Finding ID: `0425745810a3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mprintf.c:153`
- Scanner: rule-based-scanner

```text
long width;     /* width OR width parameter number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mprintf.c:153 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mprintf.c:153 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 269. 整数运算可能溢出

- Finding ID: `04d8b7c9b7a5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mprintf.c:154`
- Scanner: rule-based-scanner

```text
long precision; /* precision OR precision parameter number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mprintf.c:154 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mprintf.c:154 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 270. 整数运算可能溢出

- Finding ID: `d371cc90db1b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mprintf.c:586`
- Scanner: rule-based-scanner

```text
long param; /* current parameter to read */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mprintf.c:586 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mprintf.c:586 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 271. 整数运算可能溢出

- Finding ID: `cf804d7cd4b5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mprintf.c:587`
- Scanner: rule-based-scanner

```text
long param_num = 0; /* parameter counter */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mprintf.c:587 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mprintf.c:587 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 272. 整数运算可能溢出

- Finding ID: `f72c378b67a2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mqtt.h:53`
- Scanner: rule-based-scanner

```text
size_t nsend; /* size of sendleftovers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mqtt.h:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mqtt.h:53 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 273. 整数运算可能溢出

- Finding ID: `eab1559b2f55`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/mqtt.h:56`
- Scanner: rule-based-scanner

```text
size_t npacket; /* byte counter */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/mqtt.h:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/mqtt.h:56 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 274. 整数运算可能溢出

- Finding ID: `a2b88931ec7d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multi.c:227`
- Scanner: rule-based-scanner

```text
unsigned int action;  /* what combined action READ/WRITE this socket waits
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multi.c:227 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multi.c:227 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 275. 整数运算可能溢出

- Finding ID: `44ac822359aa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multi.c:229`
- Scanner: rule-based-scanner

```text
unsigned int users; /* number of transfers using this */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multi.c:229 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multi.c:229 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 276. 整数运算可能溢出

- Finding ID: `d3a06c3bdb87`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multi.c:231`
- Scanner: rule-based-scanner

```text
unsigned int readers; /* this many transfers want to read */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multi.c:231 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multi.c:231 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 277. 整数运算可能溢出

- Finding ID: `69c0a821a39a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multi.c:232`
- Scanner: rule-based-scanner

```text
unsigned int writers; /* this many transfers want to write */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multi.c:232 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multi.c:232 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 278. 整数运算可能溢出

- Finding ID: `6f70a4292251`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multihandle.h:96`
- Scanner: rule-based-scanner

```text
int num_easy; /* amount of entries in the linked list above. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multihandle.h:96 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multihandle.h:96 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 279. 整数运算可能溢出

- Finding ID: `91b83e7b0daa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multihandle.h:97`
- Scanner: rule-based-scanner

```text
int num_alive; /* amount of easy handles that are added but have not yet
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multihandle.h:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multihandle.h:97 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 280. 整数运算可能溢出

- Finding ID: `2ae6c5982fc3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multihandle.h:139`
- Scanner: rule-based-scanner

```text
long maxconnects; /* if >0, a fixed limit of the maximum number of entries
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multihandle.h:139 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multihandle.h:139 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 281. 整数运算可能溢出

- Finding ID: `9bd26ea09327`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multihandle.h:142`
- Scanner: rule-based-scanner

```text
long max_host_connections; /* if >0, a fixed limit of the maximum number
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multihandle.h:142 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multihandle.h:142 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 282. 整数运算可能溢出

- Finding ID: `b7262a69239c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/multihandle.h:145`
- Scanner: rule-based-scanner

```text
long max_total_connections; /* if >0, a fixed limit of the maximum number
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/multihandle.h:145 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/multihandle.h:145 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 283. 整数运算可能溢出

- Finding ID: `f3696ba3dbb3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/netrc.c:75`
- Scanner: rule-based-scanner

```text
int state_our_login = TRUE;  /* With specific_login, found *our* login
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/netrc.c:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/netrc.c:75 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 284. 整数运算可能溢出

- Finding ID: `9b83423f6700`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/openldap.c:192`
- Scanner: rule-based-scanner

```text
int proto;                 /* LDAP_PROTO_TCP/LDAP_PROTO_UDP/LDAP_PROTO_IPC */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/openldap.c:192 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/openldap.c:192 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 285. 整数运算可能溢出

- Finding ID: `3babedbcf1fb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/openldap.c:193`
- Scanner: rule-based-scanner

```text
int msgid;                 /* Current message id. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/openldap.c:193 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/openldap.c:193 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 286. 整数运算可能溢出

- Finding ID: `aa3cc395d890`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/parsedate.c:360`
- Scanner: rule-based-scanner

```text
int wdaynum = -1;  /* day of the week number, 0-6 (mon-sun) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/parsedate.c:360 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/parsedate.c:360 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 287. 整数运算可能溢出

- Finding ID: `4af853f1182f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/parsedate.c:361`
- Scanner: rule-based-scanner

```text
int monnum = -1;   /* month of the year number, 0-11 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/parsedate.c:361 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/parsedate.c:361 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 288. 整数运算可能溢出

- Finding ID: `4a44250f2f77`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/parsedate.c:362`
- Scanner: rule-based-scanner

```text
int mdaynum = -1; /* day of month, 1 - 31 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/parsedate.c:362 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/parsedate.c:362 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 289. 整数运算可能溢出

- Finding ID: `8927f27da1ef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/parsedate.c:370`
- Scanner: rule-based-scanner

```text
int part = 0; /* max 6 parts */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/parsedate.c:370 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/parsedate.c:370 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 290. 整数运算可能溢出

- Finding ID: `0beb10f40171`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/pingpong.h:51`
- Scanner: rule-based-scanner

```text
size_t cache_size;  /* size of cache in bytes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/pingpong.h:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/pingpong.h:51 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 291. 整数运算可能溢出

- Finding ID: `e51dfb156f18`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/pingpong.h:52`
- Scanner: rule-based-scanner

```text
size_t nread_resp;  /* number of bytes currently read of a server response */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/pingpong.h:52 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/pingpong.h:52 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 292. 整数运算可能溢出

- Finding ID: `e3de62a54770`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/pingpong.h:60`
- Scanner: rule-based-scanner

```text
size_t sendleft; /* number of bytes left to send from the sendthis buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/pingpong.h:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/pingpong.h:60 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 293. 整数运算可能溢出

- Finding ID: `04c73a7ccd94`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/pingpong.h:61`
- Scanner: rule-based-scanner

```text
size_t sendsize; /* total size of the sendthis buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/pingpong.h:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/pingpong.h:61 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 294. 整数运算可能溢出

- Finding ID: `4e53999d8b62`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/pop3.h:65`
- Scanner: rule-based-scanner

```text
size_t eob;             /* Number of bytes of the EOB (End Of Body) that
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/pop3.h:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/pop3.h:65 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 295. 整数运算可能溢出

- Finding ID: `41a8fc2ac42b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/pop3.h:67`
- Scanner: rule-based-scanner

```text
size_t strip;           /* Number of bytes from the start to ignore as
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/pop3.h:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/pop3.h:67 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 296. 整数运算可能溢出

- Finding ID: `c87a85dfb0de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/progress.c:406`
- Scanner: rule-based-scanner

```text
int countindex; /* amount of seconds stored in the speeder array */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/progress.c:406 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/progress.c:406 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 297. 整数运算可能溢出

- Finding ID: `bc5442cb9bf4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/rtsp.h:66`
- Scanner: rule-based-scanner

```text
long CSeq_sent; /* CSeq of this request */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/rtsp.h:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/rtsp.h:66 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 298. 整数运算可能溢出

- Finding ID: `3a03b2f3c9e3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/rtsp.h:67`
- Scanner: rule-based-scanner

```text
long CSeq_recv; /* CSeq received */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/rtsp.h:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/rtsp.h:67 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 299. 整数运算可能溢出

- Finding ID: `61f85f881db5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/share.h:47`
- Scanner: rule-based-scanner

```text
unsigned int magic; /* CURL_GOOD_SHARE */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/share.h:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/share.h:47 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 300. 整数运算可能溢出

- Finding ID: `ba9505f23151`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/smtp.h:60`
- Scanner: rule-based-scanner

```text
int rcpt_last_error;     /* The last error received for RCPT TO command */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/smtp.h:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/smtp.h:60 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 301. 整数运算可能溢出

- Finding ID: `94aec863a92e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/smtp.h:61`
- Scanner: rule-based-scanner

```text
size_t eob;              /* Number of bytes of the EOB (End Of Body) that
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/smtp.h:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/smtp.h:61 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 302. 整数运算可能溢出

- Finding ID: `118da945bc5a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/tftp.c:711`
- Scanner: rule-based-scanner

```text
size_t cb; /* Bytes currently read */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/tftp.c:711 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/tftp.c:711 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 303. 整数运算可能溢出

- Finding ID: `37f68f6d7d46`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/timeval.h:33`
- Scanner: rule-based-scanner

```text
int tv_usec;   /* microseconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/timeval.h:33 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/timeval.h:33 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 304. 整数运算可能溢出

- Finding ID: `f35aa15822de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/transfer.c:141`
- Scanner: rule-based-scanner

```text
size_t to_copy = (size*nitems < bytes_left) ? size*nitems : bytes_left;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/transfer.c:141 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/transfer.c:141 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 305. 整数运算可能溢出

- Finding ID: `c66e4c060cf5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/transfer.c:428`
- Scanner: rule-based-scanner

```text
size_t excess = 0; /* excess bytes read */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/transfer.c:428 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/transfer.c:428 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 306. 整数运算可能溢出

- Finding ID: `c2d497362d4d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urlapi.c:82`
- Scanner: rule-based-scanner

```text
long portnum; /* the numerical version */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urlapi.c:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urlapi.c:82 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 307. 整数运算可能溢出

- Finding ID: `37ec4afa2bf2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:287`
- Scanner: rule-based-scanner

```text
unsigned int version_max; /* max supported version the client wants to use */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:287 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:287 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 308. 整数运算可能溢出

- Finding ID: `8b964351cbbe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:297`
- Scanner: rule-based-scanner

```text
long certverifyresult; /* result from the certificate verification */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:297 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:297 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 309. 整数运算可能溢出

- Finding ID: `6ee72f66d97f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:318`
- Scanner: rule-based-scanner

```text
size_t max_ssl_sessions; /* SSL session id cache size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:318 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:318 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 310. 整数运算可能溢出

- Finding ID: `62e712d96eb8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:319`
- Scanner: rule-based-scanner

```text
int ca_cache_timeout;  /* Certificate store cache timeout (seconds) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:319 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:319 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 311. 整数运算可能溢出

- Finding ID: `1c7a4f7be48d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:328`
- Scanner: rule-based-scanner

```text
size_t idsize;    /* if known, otherwise 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:328 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:328 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 312. 整数运算可能溢出

- Finding ID: `a23d99ac2f79`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:329`
- Scanner: rule-based-scanner

```text
long age;         /* just a number, the higher the more recent */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:329 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:329 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 313. 整数运算可能溢出

- Finding ID: `a2e2dc0a9aa5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:330`
- Scanner: rule-based-scanner

```text
int remote_port;  /* remote port */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:330 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:330 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 314. 整数运算可能溢出

- Finding ID: `091e0d179f65`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:331`
- Scanner: rule-based-scanner

```text
int conn_to_port; /* remote port for the connection (may be -1) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:331 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:331 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 315. 整数运算可能溢出

- Finding ID: `64b07c3b0068`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:357`
- Scanner: rule-based-scanner

```text
int nc; /* nonce count */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:357 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:357 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 316. 整数运算可能溢出

- Finding ID: `387ef8fb9626`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:583`
- Scanner: rule-based-scanner

```text
int status; /* if done is TRUE, this is the status from the callback */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:583 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:583 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 317. 整数运算可能溢出

- Finding ID: `d3b62c2b696b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:643`
- Scanner: rule-based-scanner

```text
unsigned int headerbytecount;  /* only count received headers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:643 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:643 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 318. 整数运算可能溢出

- Finding ID: `167e19876cca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:644`
- Scanner: rule-based-scanner

```text
unsigned int deductheadercount; /* this amount of bytes doesn't count when
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:644 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:644 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 319. 整数运算可能溢出

- Finding ID: `7125b07cd8c4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:657`
- Scanner: rule-based-scanner

```text
int headerline;               /* counts header lines to better track the
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:657 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:657 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 320. 整数运算可能溢出

- Finding ID: `321d5279e54a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:662`
- Scanner: rule-based-scanner

```text
int httpcode;                 /* error code from the 'HTTP/1.? XXX' or
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:662 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:662 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 321. 整数运算可能溢出

- Finding ID: `90b88ff4bef3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:812`
- Scanner: rule-based-scanner

```text
int defport;            /* Default port. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:812 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:812 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 322. 整数运算可能溢出

- Finding ID: `3509d18d9bc6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:817`
- Scanner: rule-based-scanner

```text
unsigned int flags;     /* Extra particular characteristics, see PROTOPT_* */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:817 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:817 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 323. 整数运算可能溢出

- Finding ID: `1878bdc4a09b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1066`
- Scanner: rule-based-scanner

```text
int waitfor;      /* current READ/WRITE bits to wait for */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1066 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1066 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 324. 整数运算可能溢出

- Finding ID: `6714e36ea71b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1071`
- Scanner: rule-based-scanner

```text
int port;        /* which port to use locally - to connect to */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1071 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1071 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 325. 整数运算可能溢出

- Finding ID: `9fda464e054e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1072`
- Scanner: rule-based-scanner

```text
int remote_port; /* the remote port, not the proxy port! */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1072 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1072 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 326. 整数运算可能溢出

- Finding ID: `e54a12614fdf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1073`
- Scanner: rule-based-scanner

```text
int conn_to_port; /* the remote port to connect to. valid only if
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1073 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1073 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 327. 整数运算可能溢出

- Finding ID: `aca8399040f8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1076`
- Scanner: rule-based-scanner

```text
unsigned int scope_id;  /* Scope id for IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1076 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1076 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 328. 整数运算可能溢出

- Finding ID: `1f574ad6b134`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1113`
- Scanner: rule-based-scanner

```text
int httpcode;  /* Recent HTTP, FTP, RTSP or SMTP response code */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1113 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1113 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 329. 整数运算可能溢出

- Finding ID: `007c37160681`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1114`
- Scanner: rule-based-scanner

```text
int httpproxycode; /* response code from proxy when received separate */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1114 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1114 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 330. 整数运算可能溢出

- Finding ID: `6e4bb5857fc0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1115`
- Scanner: rule-based-scanner

```text
int httpversion; /* the http version number X.Y = X*10+Y */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1115 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 331. 整数运算可能溢出

- Finding ID: `17c8e8d748c3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1119`
- Scanner: rule-based-scanner

```text
unsigned long proxyauthavail; /* what proxy auth types were announced */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1119 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1119 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 332. 整数运算可能溢出

- Finding ID: `098b8651ec97`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1120`
- Scanner: rule-based-scanner

```text
unsigned long httpauthavail;  /* what host auth types were announced */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1120 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1120 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 333. 整数运算可能溢出

- Finding ID: `cca6baf0c66f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1121`
- Scanner: rule-based-scanner

```text
long numconnects; /* how many new connection did libcurl created */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1121 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1121 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 334. 整数运算可能溢出

- Finding ID: `00c3f806feb3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1125`
- Scanner: rule-based-scanner

```text
unsigned int header_size;  /* size of read header(s) in bytes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1125 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1125 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 335. 整数运算可能溢出

- Finding ID: `8499a1bda85e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1136`
- Scanner: rule-based-scanner

```text
int conn_primary_port; /* this is the destination port to the connection,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1136 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1136 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 336. 整数运算可能溢出

- Finding ID: `162bcb1d6e71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1138`
- Scanner: rule-based-scanner

```text
int conn_remote_port;  /* this is the "remote port", which is the port
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1138 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1138 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 337. 整数运算可能溢出

- Finding ID: `b6018d7a6fa2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1163`
- Scanner: rule-based-scanner

```text
int width; /* screen width at download start */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1163 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1163 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 338. 整数运算可能溢出

- Finding ID: `ec5ae93edbb9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1164`
- Scanner: rule-based-scanner

```text
int flags; /* see progress.h */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1164 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1164 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 339. 整数运算可能溢出

- Finding ID: `b1454a8c4585`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1217`
- Scanner: rule-based-scanner

```text
unsigned long want;  /* Bitmask set to the authentication methods wanted by
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1217 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1217 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 340. 整数运算可能溢出

- Finding ID: `2cd7387bcc50`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1220`
- Scanner: rule-based-scanner

```text
unsigned long avail; /* Bitmask for what the server reports to support for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1220 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1220 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 341. 整数运算可能溢出

- Finding ID: `4ccb1d1f7e0d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1261`
- Scanner: rule-based-scanner

```text
int type;   /* type of the 'tempwrite' buffer as a bitmask that is used with
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1261 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1261 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 342. 整数运算可能溢出

- Finding ID: `8d07899760cf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1339`
- Scanner: rule-based-scanner

```text
int retrycount; /* number of retries on a new connection */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1339 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1339 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 343. 整数运算可能溢出

- Finding ID: `7b60ad150464`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1341`
- Scanner: rule-based-scanner

```text
long sessionage;                  /* number of the most recent session */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1341 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1341 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 344. 整数运算可能溢出

- Finding ID: `078561f02e38`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1343`
- Scanner: rule-based-scanner

```text
unsigned int tempcount; /* number of entries in use in tempwrite, 0 - 3 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1343 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1343 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 345. 整数运算可能溢出

- Finding ID: `8506d5081035`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1344`
- Scanner: rule-based-scanner

```text
int os_errno;  /* filled in with errno whenever an error occurs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1344 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1344 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 346. 整数运算可能溢出

- Finding ID: `520d0376990b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1346`
- Scanner: rule-based-scanner

```text
long followlocation; /* redirect counter */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1346 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1346 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 347. 整数运算可能溢出

- Finding ID: `b6380f29e4d8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1347`
- Scanner: rule-based-scanner

```text
int requests; /* request counter: redirects + authentication retakes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1347 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1347 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 348. 整数运算可能溢出

- Finding ID: `933d21770957`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1387`
- Scanner: rule-based-scanner

```text
long rtsp_next_client_CSeq; /* the session's next client CSeq */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1387 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1387 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 349. 整数运算可能溢出

- Finding ID: `c3083923888d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1388`
- Scanner: rule-based-scanner

```text
long rtsp_next_server_CSeq; /* the session's next server CSeq */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1388 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1388 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 350. 整数运算可能溢出

- Finding ID: `3ea0f54f69d8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1389`
- Scanner: rule-based-scanner

```text
long rtsp_CSeq_recv; /* most recent CSeq received */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1389 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1389 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 351. 整数运算可能溢出

- Finding ID: `01b0776659d7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1637`
- Scanner: rule-based-scanner

```text
unsigned long httpauth;  /* kind of HTTP authentication to use (bitmask) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1637 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1637 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 352. 整数运算可能溢出

- Finding ID: `20992774a0e1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1638`
- Scanner: rule-based-scanner

```text
unsigned long proxyauth; /* kind of proxy authentication to use (bitmask) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1638 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1638 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 353. 整数运算可能溢出

- Finding ID: `6cc8fde57055`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1639`
- Scanner: rule-based-scanner

```text
long maxredirs;    /* maximum no. of http(s) redirects to follow, set to -1
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1639 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1639 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 354. 整数运算可能溢出

- Finding ID: `57c1c65d426b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1688`
- Scanner: rule-based-scanner

```text
unsigned int timeout;        /* ms, 0 means no timeout */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1688 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1688 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 355. 整数运算可能溢出

- Finding ID: `97887dff0ef7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1689`
- Scanner: rule-based-scanner

```text
unsigned int connecttimeout; /* ms, 0 means no timeout */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1689 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1689 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 356. 整数运算可能溢出

- Finding ID: `60cd0966cadf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1690`
- Scanner: rule-based-scanner

```text
unsigned int happy_eyeballs_timeout; /* ms, 0 is a valid value */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1690 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1690 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 357. 整数运算可能溢出

- Finding ID: `c64c3df4be91`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1691`
- Scanner: rule-based-scanner

```text
unsigned int server_response_timeout; /* ms, 0 means no timeout */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1691 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1691 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 358. 整数运算可能溢出

- Finding ID: `76c2f72506a3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1692`
- Scanner: rule-based-scanner

```text
long maxage_conn;     /* in seconds, max idle time to allow a connection that
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1692 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1692 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 359. 整数运算可能溢出

- Finding ID: `ad2a3b6384b8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1694`
- Scanner: rule-based-scanner

```text
long maxlifetime_conn; /* in seconds, max time since creation to allow a
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1694 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1694 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 360. 整数运算可能溢出

- Finding ID: `d6d6d7c2f4c4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1697`
- Scanner: rule-based-scanner

```text
long tftp_blksize;    /* in bytes, 0 means use default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1697 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1697 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 361. 整数运算可能溢出

- Finding ID: `46807541496c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1700`
- Scanner: rule-based-scanner

```text
long low_speed_limit; /* bytes/second */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1700 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1700 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 362. 整数运算可能溢出

- Finding ID: `cb4f5b33f7b1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1701`
- Scanner: rule-based-scanner

```text
long low_speed_time;  /* number of seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1701 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1701 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 363. 整数运算可能溢出

- Finding ID: `e7e9b25eeba8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1732`
- Scanner: rule-based-scanner

```text
int dns_cache_timeout; /* DNS cache timeout (seconds) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1732 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1732 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 364. 整数运算可能溢出

- Finding ID: `7f546b98b2fd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1733`
- Scanner: rule-based-scanner

```text
unsigned int buffer_size;      /* size of receive buffer to use */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1733 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1733 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 365. 整数运算可能溢出

- Finding ID: `bd27b3f31ae7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1734`
- Scanner: rule-based-scanner

```text
unsigned int upload_buffer_size; /* size of upload buffer to use,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1734 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1734 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 366. 整数运算可能溢出

- Finding ID: `48970b453fb4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1747`
- Scanner: rule-based-scanner

```text
unsigned int accepttimeout;   /* in milliseconds, 0 means no timeout */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1747 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1747 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 367. 整数运算可能溢出

- Finding ID: `90ae563f5b28`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1766`
- Scanner: rule-based-scanner

```text
int ssh_auth_types;    /* allowed SSH auth types */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1766 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1766 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 368. 整数运算可能溢出

- Finding ID: `f1999a1e2bb6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1767`
- Scanner: rule-based-scanner

```text
unsigned int new_directory_perms; /* when creating remote dirs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1767 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1767 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 369. 整数运算可能溢出

- Finding ID: `994602563d41`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1772`
- Scanner: rule-based-scanner

```text
unsigned int new_file_perms;      /* when creating remote files */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1772 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1772 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 370. 整数运算可能溢出

- Finding ID: `c06a9de44dd1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1776`
- Scanner: rule-based-scanner

```text
unsigned int scope_id;  /* Scope id for IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1776 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1776 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 371. 整数运算可能溢出

- Finding ID: `7bb5141c9e73`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1781`
- Scanner: rule-based-scanner

```text
unsigned int mime_options;      /* Mime option flags. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1781 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1781 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 372. 整数运算可能溢出

- Finding ID: `4b6a842ee6c5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1802`
- Scanner: rule-based-scanner

```text
int tcp_keepidle;     /* seconds in idle before sending keepalive probe */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1802 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1802 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 373. 整数运算可能溢出

- Finding ID: `07001a7fbfde`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1803`
- Scanner: rule-based-scanner

```text
int tcp_keepintvl;    /* seconds between TCP keepalive probes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1803 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1803 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 374. 整数运算可能溢出

- Finding ID: `02d81899e17b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1805`
- Scanner: rule-based-scanner

```text
size_t maxconnects;    /* Max idle connections in the connection cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1805 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1805 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 375. 整数运算可能溢出

- Finding ID: `d0fdc52a76ee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1807`
- Scanner: rule-based-scanner

```text
long expect_100_timeout; /* in milliseconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1807 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1807 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 376. 整数运算可能溢出

- Finding ID: `ff4f28a2ea32`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/urldata.h:1814`
- Scanner: rule-based-scanner

```text
long upkeep_interval_ms;      /* Time between calls for connection upkeep. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/urldata.h:1814 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/urldata.h:1814 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 377. 整数运算可能溢出

- Finding ID: `6ebbe1c5942c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vauth/digest.c:168`
- Scanner: rule-based-scanner

```text
size_t n = 1; /* null terminator */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vauth/digest.c:168 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vauth/digest.c:168 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 378. 整数运算可能溢出

- Finding ID: `3eb2bada9e45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vauth/ntlm.c:367`
- Scanner: rule-based-scanner

```text
size_t domoff = hostoff + hostlen;  /* This is 0: remember that host and
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vauth/ntlm.c:367 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vauth/ntlm.c:367 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 379. 整数运算可能溢出

- Finding ID: `16d12f46fe43`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/version.c:103`
- Scanner: rule-based-scanner

```text
unsigned int major = (unsigned int)(zstd_version / (100 * 100));
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/version.c:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/version.c:103 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 380. 整数运算可能溢出

- Finding ID: `59f73a57bc77`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_msh3.c:112`
- Scanner: rule-based-scanner

```text
int l_port;                        /* local port number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_msh3.c:112 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_msh3.c:112 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 381. 整数运算可能溢出

- Finding ID: `c2b1044c3dff`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_msh3.c:142`
- Scanner: rule-based-scanner

```text
int status_code; /* HTTP status code */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_msh3.c:142 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_msh3.c:142 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 382. 整数运算可能溢出

- Finding ID: `1d9e4e15ea44`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:163`
- Scanner: rule-based-scanner

```text
size_t max_stream_window;          /* max flow window for one stream */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:163 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:163 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 383. 整数运算可能溢出

- Finding ID: `c2d4ceba6a8e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:184`
- Scanner: rule-based-scanner

```text
size_t sendbuf_len_in_flight; /* sendbuf amount "in flight" */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:184 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:184 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 384. 整数运算可能溢出

- Finding ID: `2b2568378739`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:185`
- Scanner: rule-based-scanner

```text
size_t upload_blocked_len; /* the amount written last and EGAINed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:185 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:185 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 385. 整数运算可能溢出

- Finding ID: `924f5422034e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:186`
- Scanner: rule-based-scanner

```text
size_t recv_buf_nonflow; /* buffered bytes, not counting for flow control */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:186 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:186 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 386. 整数运算可能溢出

- Finding ID: `f40e9fc39797`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:189`
- Scanner: rule-based-scanner

```text
int status_code; /* HTTP status code */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:189 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:189 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 387. 整数运算可能溢出

- Finding ID: `26ef3e6614c3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:1979`
- Scanner: rule-based-scanner

```text
size_t pkts_max = 10 * pkts_chunk;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:1979 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:1979 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 388. 整数运算可能溢出

- Finding ID: `1ded5d8f41de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/curl_ngtcp2.c:2130`
- Scanner: rule-based-scanner

```text
size_t gsolen = 0;  /* this disables gso until we have a clue */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/curl_ngtcp2.c:2130 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/curl_ngtcp2.c:2130 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 389. 整数运算可能溢出

- Finding ID: `3c31e29450fe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/vquic_int.h:41`
- Scanner: rule-based-scanner

```text
size_t gsolen; /* length of individual packets in send buf */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/vquic_int.h:41 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/vquic_int.h:41 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 390. 整数运算可能溢出

- Finding ID: `b3714e5b9be7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/vquic_int.h:42`
- Scanner: rule-based-scanner

```text
size_t split_len; /* if != 0, buffer length after which GSO differs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/vquic_int.h:42 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/vquic_int.h:42 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 391. 整数运算可能溢出

- Finding ID: `fb86b54f15c9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/vquic_int.h:43`
- Scanner: rule-based-scanner

```text
size_t split_gsolen; /* length of individual packets after split_len */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/vquic_int.h:43 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/vquic_int.h:43 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 392. 整数运算可能溢出

- Finding ID: `76a6ba13bd6e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vquic/vquic_int.h:45`
- Scanner: rule-based-scanner

```text
int wblock_percent; /* percent of writes doing EAGAIN */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vquic/vquic_int.h:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vquic/vquic_int.h:45 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 393. 整数运算可能溢出

- Finding ID: `e35424bcded6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vssh/ssh.h:152`
- Scanner: rule-based-scanner

```text
int secondCreateDirs;         /* counter use by the code to see if the
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vssh/ssh.h:152 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vssh/ssh.h:152 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 394. 整数运算可能溢出

- Finding ID: `d59373ad35d1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vssh/ssh.h:155`
- Scanner: rule-based-scanner

```text
int orig_waitfor;             /* default READ/WRITE bits wait for */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vssh/ssh.h:155 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vssh/ssh.h:155 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 395. 整数运算可能溢出

- Finding ID: `950ea6a2fb13`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vssh/ssh.h:163`
- Scanner: rule-based-scanner

```text
unsigned kbd_state; /* 0 or 1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vssh/ssh.h:163 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vssh/ssh.h:163 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 396. 整数运算可能溢出

- Finding ID: `2076c2501469`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vssh/ssh.h:173`
- Scanner: rule-based-scanner

```text
unsigned sftp_recv_state; /* 0 or 1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vssh/ssh.h:173 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vssh/ssh.h:173 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 397. 整数运算可能溢出

- Finding ID: `d09102243cc5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vssh/ssh.h:174`
- Scanner: rule-based-scanner

```text
int sftp_file_index; /* for async read */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vssh/ssh.h:174 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vssh/ssh.h:174 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 398. 整数运算可能溢出

- Finding ID: `5247083f3445`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/openssl.c:2115`
- Scanner: rule-based-scanner

```text
int target = GEN_DNS; /* target type, GEN_DNS or GEN_IPADD */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/openssl.c:2115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/openssl.c:2115 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 399. 整数运算可能溢出

- Finding ID: `f36b2b47aa20`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/sectransp.c:1015`
- Scanner: rule-based-scanner

```text
size_t cbuf_size = ((size_t)CFStringGetLength(c) * 4) + 1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/sectransp.c:1015 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/sectransp.c:1015 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 400. 整数运算可能溢出

- Finding ID: `428f3fcab71c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/sectransp.c:3188`
- Scanner: rule-based-scanner

```text
int loop = 10; /* avoid getting stuck */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/sectransp.c:3188 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/sectransp.c:3188 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 401. 整数运算可能溢出

- Finding ID: `199cf5389c2b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/vtls.c:755`
- Scanner: rule-based-scanner

```text
size_t outlen = labellen + 1 + valuelen + 1; /* label:value\0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/vtls.c:755 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/vtls.c:755 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 402. 整数运算可能溢出

- Finding ID: `1e9459547523`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/vtls_int.h:51`
- Scanner: rule-based-scanner

```text
size_t count; /* number of entries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/vtls_int.h:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/vtls_int.h:51 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 403. 整数运算可能溢出

- Finding ID: `1abe8e9a2e71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/vtls_int.h:79`
- Scanner: rule-based-scanner

```text
int port;                         /* remote port at origin */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/vtls_int.h:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/vtls_int.h:79 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 404. 整数运算可能溢出

- Finding ID: `b26afb6d2e4e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/vtls_int.h:97`
- Scanner: rule-based-scanner

```text
unsigned int supports; /* bitfield, see above */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/vtls_int.h:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/vtls_int.h:97 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 405. 整数运算可能溢出

- Finding ID: `e4ae0a354a6f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/vtls/x509asn1.c:965`
- Scanner: rule-based-scanner

```text
const size_t len = ((pubkey->end - pubkey->beg - 2) * 4);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/vtls/x509asn1.c:965 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/vtls/x509asn1.c:965 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 406. 整数运算可能溢出

- Finding ID: `5765e6314f62`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ws.h:45`
- Scanner: rule-based-scanner

```text
int frame_age;        /* zero */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ws.h:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ws.h:45 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 407. 整数运算可能溢出

- Finding ID: `b6f458ce3087`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ws.h:46`
- Scanner: rule-based-scanner

```text
int frame_flags;      /* See the CURLWS_* defines */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ws.h:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ws.h:46 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 408. 整数运算可能溢出

- Finding ID: `efc488a62391`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `lib/ws.h:59`
- Scanner: rule-based-scanner

```text
unsigned int xori; /* xor index */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ws.h:59 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ws.h:59 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 409. 整数运算可能溢出

- Finding ID: `0f976f3e0c17`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `packages/OS400/ccsidcurl.c:400`
- Scanner: rule-based-scanner

```text
int l = convert(*bufp, *left, ccsid, *stringp, -1, ASCII_CCSID);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/ccsidcurl.c:400 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/ccsidcurl.c:400 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 410. 整数运算可能溢出

- Finding ID: `311a69b18cdf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `packages/OS400/ccsidcurl.c:714`
- Scanner: rule-based-scanner

```text
cp = malloc(MAX_CONV_EXPANSION * l);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/ccsidcurl.c:714 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/ccsidcurl.c:714 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 411. 整数运算可能溢出

- Finding ID: `fcac48e5c26d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `packages/OS400/ccsidcurl.c:1034`
- Scanner: rule-based-scanner

```text
b = malloc(MAX_CONV_EXPANSION * len);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/ccsidcurl.c:1034 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/ccsidcurl.c:1034 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 412. 整数运算可能溢出

- Finding ID: `3af2061f3e8d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `packages/OS400/os400sys.c:71`
- Scanner: rule-based-scanner

```text
unsigned long size;            /* Buffer size. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packages/OS400/os400sys.c:71 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packages/OS400/os400sys.c:71 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 413. 整数运算可能溢出

- Finding ID: `e03e6b7e458b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cb_hdr.c:76`
- Scanner: rule-based-scanner

```text
const size_t cb = size * nmemb;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cb_hdr.c:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cb_hdr.c:76 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 414. 整数运算可能溢出

- Finding ID: `847c3a5cce24`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cb_wrt.c:93`
- Scanner: rule-based-scanner

```text
size_t newlen = len + 13; /* nul + 1-11 digits + dot */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cb_wrt.c:93 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cb_wrt.c:93 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 415. 整数运算可能溢出

- Finding ID: `f8b6e6b32992`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cb_wrt.c:160`
- Scanner: rule-based-scanner

```text
size_t bytes = sz * nmemb;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cb_wrt.c:160 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cb_wrt.c:160 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 416. 整数运算可能溢出

- Finding ID: `41b070a25ba7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:58`
- Scanner: rule-based-scanner

```text
unsigned long authtype;   /* auth bitmask */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:58 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:58 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 417. 整数运算可能溢出

- Finding ID: `17ba5aae8114`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:102`
- Scanner: rule-based-scanner

```text
int proxyver;             /* set to CURLPROXY_HTTP* define */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:102 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:102 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 418. 整数运算可能溢出

- Finding ID: `ca41268a6bbf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:196`
- Scanner: rule-based-scanner

```text
long create_file_mode; /* CURLOPT_NEW_FILE_PERMS */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:196 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:196 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 419. 整数运算可能溢出

- Finding ID: `7e940df3241f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:221`
- Scanner: rule-based-scanner

```text
unsigned long socks5_auth;/* auth bitmask for socks5 proxies */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:221 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:221 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 420. 整数运算可能溢出

- Finding ID: `271d03f53c31`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:229`
- Scanner: rule-based-scanner

```text
long req_retry;           /* number of retries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:229 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:229 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 421. 整数运算可能溢出

- Finding ID: `eecfd85f86de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:232`
- Scanner: rule-based-scanner

```text
long retry_delay;         /* delay between retries (in seconds) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:232 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:232 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 422. 整数运算可能溢出

- Finding ID: `c2b1e213ce2a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:233`
- Scanner: rule-based-scanner

```text
long retry_maxtime;       /* maximum time to keep retrying */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:233 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:233 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 423. 整数运算可能溢出

- Finding ID: `e15039a4ea27`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:238`
- Scanner: rule-based-scanner

```text
long mime_options;        /* Mime option flags. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:238 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:238 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 424. 整数运算可能溢出

- Finding ID: `f04b734f9e89`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:239`
- Scanner: rule-based-scanner

```text
long tftp_blksize;        /* TFTP BLKSIZE option */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:239 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:239 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 425. 整数运算可能溢出

- Finding ID: `14a0ca5d0490`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:252`
- Scanner: rule-based-scanner

```text
int default_node_flags;   /* default flags to search for each 'node', which
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:252 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:252 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 426. 整数运算可能溢出

- Finding ID: `83818adc7de1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:279`
- Scanner: rule-based-scanner

```text
long happy_eyeballs_timeout_ms; /* happy eyeballs timeout in milliseconds.
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:279 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:279 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 427. 整数运算可能溢出

- Finding ID: `0bf7b4e1a97e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:313`
- Scanner: rule-based-scanner

```text
int progressmode;               /* CURL_PROGRESS_BAR / CURL_PROGRESS_STATS */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:313 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:313 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 428. 整数运算可能溢出

- Finding ID: `0e3305b95d7a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_cfgable.h:317`
- Scanner: rule-based-scanner

```text
long ms_per_transfer;           /* start next transfer after (at least) this
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_cfgable.h:317 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_cfgable.h:317 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 429. 整数运算可能溢出

- Finding ID: `f7f354ed1aa8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_easysrc.h:37`
- Scanner: rule-based-scanner

```text
extern int easysrc_mime_count;  /* Number of curl_mime variables */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_easysrc.h:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_easysrc.h:37 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 430. 整数运算可能溢出

- Finding ID: `4e36bbabd02c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_easysrc.h:38`
- Scanner: rule-based-scanner

```text
extern int easysrc_slist_count; /* Number of curl_slist variables */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_easysrc.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_easysrc.h:38 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 431. 整数运算可能溢出

- Finding ID: `a621556793fb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_getparam.c:1008`
- Scanner: rule-based-scanner

```text
long numerator = 60*60*1000; /* default per hour */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_getparam.c:1008 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_getparam.c:1008 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 432. 整数运算可能溢出

- Finding ID: `2a789fc4ed49`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_getpass.c:74`
- Scanner: rule-based-scanner

```text
int       unused;        /* unused     */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_getpass.c:74 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_getpass.c:74 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 433. 整数运算可能溢出

- Finding ID: `d0597b29b7f9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_operate.c:2232`
- Scanner: rule-based-scanner

```text
static long all_added; /* number of easy handles currently added */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_operate.c:2232 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_operate.c:2232 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 434. 整数运算可能溢出

- Finding ID: `7c88a3dda357`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_operate.h:44`
- Scanner: rule-based-scanner

```text
unsigned int urlnum; /* the index of the given URL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_operate.h:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_operate.h:44 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 435. 整数运算可能溢出

- Finding ID: `0762bdb80a79`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_sdecls.h:90`
- Scanner: rule-based-scanner

```text
int            flags;     /* options - composed of GETOUT_* bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_sdecls.h:90 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_sdecls.h:90 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 436. 整数运算可能溢出

- Finding ID: `5952f854dadd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_sdecls.h:91`
- Scanner: rule-based-scanner

```text
int            num;       /* which URL number in an invocation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_sdecls.h:91 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_sdecls.h:91 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 437. 整数运算可能溢出

- Finding ID: `42f1906356a4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_setopt.c:318`
- Scanner: rule-based-scanner

```text
long rest = lval;           /* bits not handled yet */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_setopt.c:318 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_setopt.c:318 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 438. 整数运算可能溢出

- Finding ID: `02ad36e9e704`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_urlglob.c:92`
- Scanner: rule-based-scanner

```text
size_t opos = *posp-1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_urlglob.c:92 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_urlglob.c:92 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 439. 整数运算可能溢出

- Finding ID: `e63657d1a01d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_urlglob.c:370`
- Scanner: rule-based-scanner

```text
int globindex = 0; /* count "actual" globs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_urlglob.c:370 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_urlglob.c:370 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 440. 整数运算可能溢出

- Finding ID: `29dadbb8d339`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_urlglob.h:36`
- Scanner: rule-based-scanner

```text
int globindex; /* the number of this particular glob or -1 if not used
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_urlglob.h:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_urlglob.h:36 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 441. 整数运算可能溢出

- Finding ID: `32ad03752c0c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tool_urlglob.h:70`
- Scanner: rule-based-scanner

```text
size_t pos;        /* column position of error or 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tool_urlglob.h:70 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tool_urlglob.h:70 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 442. 整数运算可能溢出

- Finding ID: `df0a4f27fb55`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/var.h:34`
- Scanner: rule-based-scanner

```text
size_t clen; /* content length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/var.h:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/var.h:34 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
