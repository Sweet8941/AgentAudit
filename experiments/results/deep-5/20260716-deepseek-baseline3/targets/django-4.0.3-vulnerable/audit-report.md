# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\1\AgentAudit\datasets\ground-truth\checkouts\django-vulnerable`
- Source files: 2748
- Languages: JavaScript(38), Python(2709), Shell(1)
- Frameworks: Django
- Dependency files: package.json, pyproject.toml, tests/admin_scripts/custom_templates/project_template/additional_dir/requirements.txt
- Entry points: 2
- Symbols indexed: 500
- Data-flow facts: 1500

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 322
- Critical / High: 61
- Priority triage: 0
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{"raw": 1486, "after_filter": 355, "after_dedup": 354, "security": 322, "quality": 32, "priority": 0, "review": 232, "context": 90}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 15.0, "hard_limit_cny": 19.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`
- Cost-aware evidence iterations: 30
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 0 已确认, 1 已排除, 836 待验证 (来自 2026-07-16T09:23:24). |
| recon-agent | repository_analysis | completed | 识别 2748 个源码文件、3 个依赖文件、2 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: python / Django; 启动命令: python manage.py runserver 0.0.0.0:8000; Docker: 未在 PATH 或常见位置发现 |
| scanner-agent | static_scan | completed | 产生 322 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 5 of 5 selected findings. |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 73358c900b3b: 4 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 1c00888aa56e: 4 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | a43c9a9869d3: 4 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 65303ec51418: 4 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 02e294ce3224: 4 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | ddd5325356c1: 3 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | ec32ba0f6a12: 3 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 6ce4c07e8537: 3 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| evidence-planner | iterative_verification | completed | a4e8605ee507: 1 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9448c68c13a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3235bb9433ed 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，91a8d1366e4f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d709762cb824 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，559f3c6dc2f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0b5c07737dcf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，40d32985148b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，81f8d7cb76c0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e312c46a5bc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，148195da2312 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7621552eb75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ddd8e46c9cbb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3cb8b0485dc8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，842b874877bd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5fd9f8437902 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5f5fb65e73c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a038a8a6c3db 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ecfefb24fb29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e73ff62a0503 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c3c40284879b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，81a5a0df47b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，72d2cec87c84 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6d54abcf643a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，980d021a7151 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93bf7e70dc90 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，10ac76525bbf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，27ac9c234a8e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，68d739d6e445 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，22d4027b3418 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6020e4bc13c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8b53af7e586a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，36256d065743 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，702704464408 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，243b7ebdc0f5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，36d13967c0dd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，181addac33b9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1180f466ae34 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，20250106298f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，28353726f45e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，40d28ca1f751 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，179f04f5b559 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bfd864cdd371 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f412cd56efbe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ec9751de501 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba8917b48332 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b4723893116d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，143c136f0457 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6196d35559f0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d6c5dd7c368d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a5b82a91b940 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f08c645612f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2bcd6ee41f71 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa1b1791932a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，174ea4259393 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6777504bdae6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，deb3ec3fd73c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ab85df1a81c6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c1c0c8a2aa9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9a611cff1650 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f1c41fefdb01 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e2da1ffcd715 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7e105664aa3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f68eb52c08eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c495a5be2beb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff0147a93922 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，14b4bf5d4054 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，56133244df61 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，67336b0cda25 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7afe2d04e80 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，581815bc7500 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，91c91605e67c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，56a610af58c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64f13b358265 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e604cd9fa85b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e4e3b5b90dc9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0de53948b894 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d7f80c9bd45 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a97ef189c702 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a061abba15fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ada18031dc9d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3f3f3f821b9a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7f0d95418fc8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7633e082ab46 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d187e3a7999e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba8cb2a36282 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6297e4b969e1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d85930703b85 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a45b5dcadf0e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f18c34e4aeaa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b986658e09d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3dfca4f166e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dadfa57095cf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c9c20296670 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，051bf737d43b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，59f3984c7ecf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，abc2ba902161 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f2db25aa4bd0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d65d3264801 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1895107680f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c65b7d7d14c9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6dce6ad3a15c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d8aab486570d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8a84f9c0dcdb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64ec9a47a337 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6273a378adee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cf71fee5e967 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f66ad37702b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，26c51d0daf6f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，16b37d512cee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e5e23407587e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7f895aeaa6b2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a052264e23f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45400f8824f6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a93c19b1b9a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6c89b65cd603 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ecb85bbad8f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，234a5a30310c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42ad0c3e6650 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9b5cd86df097 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2f09891284e6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，33ca5ccaec74 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0534e452585c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，418aede3ed76 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，53fbab4b78b8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5d210e9e5f77 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，02eb69461dec 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，01e46dd3ad22 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，efd99877cfa6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba6304c8c599 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3fb6ebe3d3c1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7f1caf6387ce 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d19bfdc07f76 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8a0ba9d45e23 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ce555e3b4bc0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，28a96018c813 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，994f39cc2f3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，71f1dc291a77 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d0d68f75c522 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4d93154a0715 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ef53245e8629 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1a0e15ee4425 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2248a67af941 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cda58f33bb87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c0f0ccc9e370 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0170356accde 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d04014171968 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f3a624335c26 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0602248993d3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，96ca5d2936ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5ff39b69e3e8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7719df47d029 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa45475ec7f3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，473957563fde 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13fe272d5b29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8a13fcd72321 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，55b6aa1996b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，90630c4f5968 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e16ea4ba6cc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f64d9efdd2f7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1478fc6bce12 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ddff8f86a3ea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e85d5f3d4550 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，072c0fee0d4a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d13ed5cb3729 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e4307d12f025 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa88226ed5a9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8b74fe090058 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，82cb42bc0e49 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a7f5d717f19a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bf720f83b2e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，86f3f8bdf68b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c115cdda7130 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，162c9849346a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c0f17e637389 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9b83a68cade5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c92218bd967b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13a4d30a2c82 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64de23692f4b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1108da6f8d45 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c41d4ba8d80e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e185086ab20 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1e4c3a2c7ea3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c809199124e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e01852295e52 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17253a960bb3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c37d034f221c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，15f500b3501c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b73242db6b5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8aa939442651 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7578a5cd0dce 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7d770128684d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8ce8dac2a8cc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，602ec48bbd48 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，08799036c4ac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b541587dd5d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6364f69d23eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e70f4773f0c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2908ed6ab45a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0d72e3fbffb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3709804a673a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，512bf4115f40 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，63e9a8d406c3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb51ca6e95d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，148db07d5e5d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，110cd203d64c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e77bf8df9b9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e79de6014d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad236d63cdb3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f460d3986e52 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，595e8621a562 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，277350cc7b10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e273fa3d0f63 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，564b6a64a534 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1e7224056dd9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97ee82796f8e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，89cddfa631d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，94cdecdb0430 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，551eecaf9a4c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3595f5ab7231 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，47b33349a312 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af2121050446 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a18ec459aaed 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，78cd22b27412 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5f486f1578d2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ab0c7a65a7a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，62d61f389f93 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f973a1285a68 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae6cbeab4ae3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7b876f6f1e3d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，79bcbd88804d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，38efa575036a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8f59d3664bf6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c819debdf12 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c3e3d2a405e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，988ce79428a0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c4dff30d6cc0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，368a79861f31 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1ad547a65fd6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19590b65a3b0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，329b80e589bd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，feef25efd8e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9ac92868626b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a7fa2f1157f3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，09c62284211c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0ef55dcd9edf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2eebe07301b6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6620009dddbb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，986e78cdcc89 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93fb209a40bd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，da7b04ac4adb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1082d2c5413b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，38644e17e0a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e66aca3758e7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，29dee664d66a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45047c61719c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3d152c43eba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2d93574c8951 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bd11c11250ca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bcce9f4e26e1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9791fa080d47 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5a5af5dfdd71 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b8ff79fa97bd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2cafcac20419 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，24564feed24a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8920520977c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，71bffcd5faac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，da80022ae280 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5d1b619a0eb8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e85679ebaf8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c30db6d63ff7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5bc7dbe3a177 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，635f828bb7dd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，907dc2a1231d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，66306af88636 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，07fa42273a32 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c97f18cacf0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，061e21ef1e25 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a31690d3124b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17c0403fad72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1ad3e41374b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17a32abcc08e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2bd02295cca1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cc0c62efafcb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dce479623698 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f402e3395968 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，163544a0e4b2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f0ac37cc8465 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b98f393d0894 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6d1274f922a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5e27f6c3c29d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dad37abc89b9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，21db3e22cc21 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d4afe0940e06 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9d4936a5f63f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1f0532ec5283 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5ab236e9e13d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bcc643bc5a75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，02306d3d1d61 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，74bc2f1d34ee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e5d4dbf7d9f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba7cb4e655a2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，91f57dd71bb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45dc404e4f19 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bd5e0cc0557a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a8b6125a35d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，838936e44608 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1f3f8af9eb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e549a4ecd91 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d301e3af56cf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，36debd5d6300 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e59dc178c872 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c879bc86315 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，61156fe0686c 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 322
- Reviewed findings: 8
- Validation artifacts: 8
- Evidence graphs: 322
- Evidence ledger entries: 799

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 363 | 10.69s | Rule scanner completed with 363 finding(s). | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\rule-based-scanner-execution.json |
| semgrep | failed | 0 | 600.17s | Semgrep produced no JSON output. Exit code: 124. Details: Command timed out after 600s: C:\Users\yayag\anaconda3\python.exe -c import sys; sys.argv[0]='semgrep'; from semgrep.console_scripts.pysemgrep import main; main() scan --config auto --json --quiet E:\Code\semester6\AgentAudit\1\AgentAudit\datasets\ground-truth\checkouts\django-vulnerable | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\semgrep-execution.json |
| gitleaks | completed | 7 | 2.33s | Gitleaks completed with 7 finding(s). | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\gitleaks-execution.json |
| bandit | completed | 1116 | 38.05s | Bandit completed with 1116 finding(s). | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\bandit-execution.json |
| osv | completed | 0 | 1.66s | osv-scanner completed with 0 finding(s). | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\osv-execution.json |
| pip-audit | failed | 0 | 41.52s | pip-audit produced no JSON output. Exit code: 1. Details: ERROR:pip_audit._cli:Failed to upgrade `pip`: ['C:\\Users\\yayag\\AppData\\Local\\Temp\\tmpxj9njgfq\\Scripts\\python.exe', '-m', 'pip', 'install', '--upgrade', 'pip', 'wheel', 'setuptools'] | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\pip-audit-execution.json |
| npm-audit | completed | 0 | 4.03s | npm audit completed with 0 finding(s). | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\npm-audit-execution.json |
| gosec | skipped | 0 | 0.00s | No Go source files found. | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\gosec-execution.json |
| codeql | completed | 0 | 14.03s | CodeQL completed with 0 finding(s). Languages: python, javascript-typescript. Build strategy: per-language database creation. | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\codeql-execution.json |
| joern | skipped | 0 | 0.06s | Joern skipped because this target has 2748 source files, above AGENTAUDIT_JOERN_MAX_SOURCE_FILES=500. Raise the limit or run a narrower source subtree for deep CPG analysis. | experiments\results\deep-5\20260716-deepseek-baseline3\targets\django-4.0.3-vulnerable\tool-execution\joern-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| High | review | Bandit B324 | `django/contrib/auth/hashers.py` | 634 | Use of weak SHA1 hash for security. Consider usedforsecurity=False | Needs Review | 0.67 |
| High | review | Bandit B324 | `django/contrib/auth/hashers.py` | 676 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Review | 0.67 |
| High | review | Bandit B324 | `django/contrib/auth/hashers.py` | 727 | Use of weak SHA1 hash for security. Consider usedforsecurity=False | Needs Review | 0.67 |
| High | review | Bandit B324 | `django/contrib/auth/hashers.py` | 773 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Review | 0.67 |
| High | review | Bandit B324 | `django/contrib/staticfiles/storage.py` | 92 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/core/cache/backends/filebased.py` | 132 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/core/cache/utils.py` | 7 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/db/backends/sqlite3/base.py` | 252 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/db/backends/sqlite3/base.py` | 262 | Use of weak SHA1 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/db/backends/utils.py` | 259 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/template/loaders/cached.py` | 96 | Use of weak SHA1 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/utils/cache.py` | 122 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/utils/cache.py` | 348 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/utils/cache.py` | 353 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B324 | `django/utils/cache.py` | 365 | Use of weak MD5 hash for security. Consider usedforsecurity=False | Needs Verification | 0.33 |
| High | review | Bandit B602 | `scripts/manage_translations.py` | 84 | subprocess call with shell=True identified, security issue. | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `django/core/cache/backends/db.py` | 96 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | review | Insecure Deserialization | `django/core/cache/backends/filebased.py` | 36 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | review | Insecure Deserialization | `django/core/cache/backends/filebased.py` | 69 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | review | Insecure Deserialization | `django/core/cache/backends/filebased.py` | 147 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | review | Insecure Deserialization | `django/core/cache/backends/locmem.py` | 42 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | review | Insecure Deserialization | `django/core/cache/backends/locmem.py` | 72 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `django/core/serializers/base.py` | 26 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| High | review | Bandit B613 | `django/conf/locale/ar/formats.py` | 10 | A Python source file contains bidirectional control characters ('\u200f'). | Needs Verification | 0.33 |
| High | review | Bandit B613 | `django/conf/locale/fa/formats.py` | 11 | A Python source file contains bidirectional control characters ('\u200f'). | Needs Verification | 0.33 |
| Medium | review | Bandit B703 | `django/contrib/admin/helpers.py` | 151 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/helpers.py` | 151 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/helpers.py` | 181 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/helpers.py` | 181 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/helpers.py` | 187 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/helpers.py` | 187 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/options.py` | 355 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/options.py` | 355 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/options.py` | 357 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/options.py` | 357 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/options.py` | 960 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/templatetags/admin_list.py` | 49 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/templatetags/admin_list.py` | 49 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/templatetags/admin_list.py` | 102 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/templatetags/admin_list.py` | 240 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/templatetags/admin_list.py` | 240 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/templatetags/admin_list.py` | 288 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/templatetags/admin_list.py` | 288 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admin/templatetags/admin_list.py` | 319 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admin/templatetags/admin_list.py` | 319 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/admindocs/utils.py` | 88 | Potential XSS on mark_safe function. | Needs Review | 0.50 |
| Medium | review | Bandit B308 | `django/contrib/admindocs/utils.py` | 88 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Needs Review | 0.50 |
| Medium | review | Bandit B703 | `django/contrib/flatpages/views.py` | 67 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/contrib/flatpages/views.py` | 67 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/contrib/flatpages/views.py` | 68 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/contrib/flatpages/views.py` | 68 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/mysql/schema.py` | 60 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/mysql/schema.py` | 76 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/oracle/schema.py` | 108 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/postgis/operations.py` | 330 | SQL 查询疑似通过字符串拼接构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/spatialite/operations.py` | 151 | SQL 查询疑似通过字符串拼接构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/spatialite/schema.py` | 88 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/contrib/gis/db/backends/spatialite/schema.py` | 119 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `django/contrib/gis/serializers/geojson.py` | 63 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B307 | `django/contrib/gis/serializers/geojson.py` | 63 | Use of possibly insecure function - consider using safer ast.literal_eval. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/contrib/humanize/templatetags/humanize.py` | 61 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/contrib/humanize/templatetags/humanize.py` | 61 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/contrib/messages/storage/cookie.py` | 38 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/contrib/messages/storage/cookie.py` | 38 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B310 | `django/contrib/sitemaps/__init__.py` | 29 | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | Candidate | 0.33 |
| High | review | SQL Injection | `django/contrib/sites/management.py` | 47 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| Medium | review | Bandit B301 | `django/core/cache/backends/db.py` | 96 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| High | review | SQL Injection | `django/core/cache/backends/db.py` | 121 | SQL 查询疑似通过字符串拼接构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/core/cache/backends/db.py` | 285 | SQL 查询疑似通过字符串拼接构造 | Needs Verification | 0.33 |
| Medium | review | Bandit B301 | `django/core/cache/backends/filebased.py` | 36 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| Medium | review | Bandit B301 | `django/core/cache/backends/filebased.py` | 69 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| Medium | review | Bandit B301 | `django/core/cache/backends/filebased.py` | 147 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| Medium | review | Bandit B301 | `django/core/cache/backends/locmem.py` | 42 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| Medium | review | Bandit B301 | `django/core/cache/backends/locmem.py` | 72 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| High | review | SQL Injection | `django/core/management/commands/createcachetable.py` | 120 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/core/management/commands/createcachetable.py` | 127 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/core/management/commands/loaddata.py` | 137 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `django/core/management/commands/shell.py` | 78 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B102 | `django/core/management/commands/shell.py` | 78 | Use of exec detected. | Candidate | 0.33 |
| High | review | Unsafe Evaluation | `django/core/management/commands/shell.py` | 117 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B102 | `django/core/management/commands/shell.py` | 117 | Use of exec detected. | Candidate | 0.33 |
| High | review | Unsafe Evaluation | `django/core/management/commands/shell.py` | 127 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B102 | `django/core/management/commands/shell.py` | 127 | Use of exec detected. | Candidate | 0.33 |
| Medium | review | Bandit B310 | `django/core/management/templates.py` | 309 | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | Candidate | 0.33 |
| Medium | review | Bandit B301 | `django/core/serializers/base.py` | 26 | Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue. | Candidate | 0.33 |
| Medium | review | Bandit B319 | `django/core/serializers/xml_serializer.py` | 189 | Using xml.dom.pulldom.parse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.dom.pulldom.parse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called | Candidate | 0.33 |
| High | review | SQL Injection | `django/db/backends/base/operations.py` | 442 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/base/schema.py` | 157 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/base/schema.py` | 496 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/base/schema.py` | 683 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/base/schema.py` | 1689 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/oracle/creation.py` | 330 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/postgresql/schema.py` | 247 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/sqlite3/introspection.py` | 177 | SQL 查询疑似通过字符串拼接构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/sqlite3/schema.py` | 349 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `django/db/backends/utils.py` | 87 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| Medium | review | Bandit B703 | `django/forms/forms.py` | 317 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/forms/forms.py` | 317 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/forms/forms.py` | 343 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/forms/forms.py` | 343 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/forms/utils.py` | 52 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/forms/utils.py` | 52 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/forms/widgets.py` | 94 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/forms/widgets.py` | 94 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/forms/widgets.py` | 281 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/forms/widgets.py` | 281 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| High | review | SQL Injection | `django/middleware/csrf.py` | 336 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | Secret Exposure | `django/template/base.py` | 653 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| Medium | review | Bandit B703 | `django/template/base.py` | 731 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/base.py` | 731 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/base.py` | 741 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/base.py` | 741 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/base.py` | 827 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/base.py` | 827 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/base.py` | 849 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/base.py` | 849 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/base.py` | 1000 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 48 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 48 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 175 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 175 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 202 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 202 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 233 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 233 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 374 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 374 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 386 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 386 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 433 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 433 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 469 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 469 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 483 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 483 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 490 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 490 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 500 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 500 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 595 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 595 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaultfilters.py` | 717 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaultfilters.py` | 717 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaulttags.py` | 55 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaulttags.py` | 55 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/template/defaulttags.py` | 245 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/defaulttags.py` | 245 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| High | review | Unsafe Evaluation | `django/template/defaulttags.py` | 877 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B703 | `django/template/loader_tags.py` | 79 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/template/loader_tags.py` | 79 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| High | review | Unsafe Evaluation | `django/template/smartif.py` | 58 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `django/template/smartif.py` | 84 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `django/template/smartif.py` | 137 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B703 | `django/templatetags/i18n.py` | 95 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/templatetags/i18n.py` | 95 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 40 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 40 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 65 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 65 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 87 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 87 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 114 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 114 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 131 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 131 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 345 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 345 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 348 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 348 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 352 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 352 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/html.py` | 382 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/html.py` | 382 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/numberformat.py` | 35 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/numberformat.py` | 35 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/translation/trans_real.py` | 384 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/translation/trans_real.py` | 384 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| Medium | review | Bandit B703 | `django/utils/translation/trans_real.py` | 396 | Potential XSS on mark_safe function. | Candidate | 0.33 |
| Medium | review | Bandit B308 | `django/utils/translation/trans_real.py` | 396 | Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed. | Candidate | 0.33 |
| High | review | Command Injection | `django/utils/version.py` | 90 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `scripts/manage_translations.py` | 84 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `scripts/manage_translations.py` | 221 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Bandit B307 | `scripts/manage_translations.py` | 221 | Use of possibly insecure function - consider using safer ast.literal_eval. | Candidate | 0.33 |
| Low | review | Bandit B110 | `django/apps/config.py` | 115 | Try, Except, Pass detected. | Needs Review | 0.50 |
| Low | review | Bandit B110 | `django/apps/config.py` | 198 | Try, Except, Pass detected. | Needs Review | 0.50 |
| Low | review | Bandit B110 | `django/contrib/sessions/backends/base.py` | 109 | Try, Except, Pass detected. | Candidate | 0.33 |
| Low | review | Bandit B403 | `django/core/cache/backends/db.py` | 3 | Consider possible security implications associated with pickle module. | Candidate | 0.33 |
| Low | review | Bandit B403 | `django/core/cache/backends/filebased.py` | 5 | Consider possible security implications associated with pickle module. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/core/cache/backends/filebased.py` | 111 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B403 | `django/core/cache/backends/locmem.py` | 2 | Consider possible security implications associated with pickle module. | Candidate | 0.33 |
| Low | review | Bandit B403 | `django/core/cache/backends/memcached.py` | 3 | Consider possible security implications associated with pickle module. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/core/cache/backends/redis.py` | 70 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B404 | `django/core/management/commands/dbshell.py` | 1 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B404 | `django/core/management/utils.py` | 4 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B603 | `django/core/management/utils.py` | 20 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B403 | `django/core/serializers/base.py` | 4 | Consider possible security implications associated with pickle module. | Candidate | 0.33 |
| Low | review | Bandit B409 | `django/core/serializers/xml_serializer.py` | 5 | Using pulldom to parse untrusted XML data is known to be vulnerable to XML attacks. Replace pulldom with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. | Candidate | 0.33 |
| Low | review | Bandit B406 | `django/core/serializers/xml_serializer.py` | 6 | Using handler to parse untrusted XML data is known to be vulnerable to XML attacks. Replace handler with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. | Candidate | 0.33 |
| Low | review | Bandit B406 | `django/core/serializers/xml_serializer.py` | 7 | Using ExpatParser to parse untrusted XML data is known to be vulnerable to XML attacks. Replace ExpatParser with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. | Candidate | 0.33 |
| Low | review | Bandit B404 | `django/db/backends/base/client.py` | 2 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B603 | `django/db/backends/base/client.py` | 28 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B404 | `django/db/backends/mysql/creation.py` | 2 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B603 | `django/db/backends/mysql/creation.py` | 77 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B603 | `django/db/backends/mysql/creation.py` | 80 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B110 | `django/http/response.py` | 309 | Try, Except, Pass detected. | Candidate | 0.33 |
| Low | review | Bandit B110 | `django/http/response.py` | 384 | Try, Except, Pass detected. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/template/defaultfilters.py` | 628 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B403 | `django/urls/resolvers.py` | 13 | Consider possible security implications associated with PicklingError module. | Candidate | 0.33 |
| Low | review | Bandit B404 | `django/utils/autoreload.py` | 6 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B603 | `django/utils/autoreload.py` | 274 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B110 | `django/utils/autoreload.py` | 338 | Try, Except, Pass detected. | Candidate | 0.33 |
| Low | review | Bandit B110 | `django/utils/http.py` | 151 | Try, Except, Pass detected. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/utils/lorem_ipsum.py` | 235 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/utils/lorem_ipsum.py` | 236 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/utils/lorem_ipsum.py` | 240 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/utils/lorem_ipsum.py` | 249 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B311 | `django/utils/lorem_ipsum.py` | 283 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Candidate | 0.33 |
| Low | review | Bandit B404 | `django/utils/version.py` | 4 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B607 | `django/utils/version.py` | 86 | Starting a process with a partial executable path | Candidate | 0.33 |
| Low | review | Bandit B602 | `django/utils/version.py` | 90 | subprocess call with shell=True seems safe, but may be changed in the future, consider rewriting without shell | Candidate | 0.33 |
| Low | review | Bandit B406 | `django/utils/xmlutils.py` | 6 | Using XMLGenerator to parse untrusted XML data is known to be vulnerable to XML attacks. Replace XMLGenerator with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. | Candidate | 0.33 |
| Low | review | Bandit B404 | `scripts/manage_translations.py` | 23 | Consider possible security implications associated with the subprocess module. | Candidate | 0.33 |
| Low | review | Bandit B607 | `scripts/manage_translations.py` | 132 | Starting a process with a partial executable path | Candidate | 0.33 |
| Low | review | Bandit B603 | `scripts/manage_translations.py` | 132 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B607 | `scripts/manage_translations.py` | 159 | Starting a process with a partial executable path | Candidate | 0.33 |
| Low | review | Bandit B603 | `scripts/manage_translations.py` | 159 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B607 | `scripts/manage_translations.py` | 175 | Starting a process with a partial executable path | Candidate | 0.33 |
| Low | review | Bandit B603 | `scripts/manage_translations.py` | 175 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B607 | `scripts/manage_translations.py` | 191 | Starting a process with a partial executable path | Candidate | 0.33 |
| Low | review | Bandit B603 | `scripts/manage_translations.py` | 191 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Low | review | Bandit B607 | `scripts/manage_translations.py` | 192 | Starting a process with a partial executable path | Candidate | 0.33 |
| Low | review | Bandit B603 | `scripts/manage_translations.py` | 192 | subprocess call - check for execution of untrusted input. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 70 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 121 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 144 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 170 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 178 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 189 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 225 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 246 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 263 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 276 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/core/cache/backends/db.py` | 285 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Insecure Random | `django/core/cache/backends/redis.py` | 70 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Bandit B608 | `django/db/backends/mysql/base.py` | 334 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/mysql/introspection.py` | 140 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/mysql/schema.py` | 112 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/oracle/base.py` | 283 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/oracle/introspection.py` | 161 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/oracle/schema.py` | 54 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/oracle/schema.py` | 136 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/postgresql/introspection.py` | 103 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Insecure Random | `django/db/backends/sqlite3/base.py` | 284 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Bandit B608 | `django/db/backends/sqlite3/base.py` | 375 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/sqlite3/base.py` | 414 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/sqlite3/introspection.py` | 420 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/sqlite3/introspection.py` | 441 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/sqlite3/schema.py` | 327 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/sqlite3/schema.py` | 485 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B610 | `django/db/models/fields/related_descriptors.py` | 1021 | Use of extra potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 243 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 366 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 379 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 386 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 431 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 445 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 1404 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Bandit B611 | `django/db/models/sql/compiler.py` | 1705 | Use of RawSQL potential SQL attack vector. | Candidate | 0.33 |
| Medium | context | Insecure Random | `django/utils/lorem_ipsum.py` | 235 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `django/utils/lorem_ipsum.py` | 236 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `django/utils/lorem_ipsum.py` | 249 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Dangerous Configuration | `django/views/csrf.py` | 148 | Debug 模式或宽松 CORS 配置 | Candidate | 0.40 |
| Medium | context | Dangerous Configuration | `django/views/debug.py` | 25 | Debug 模式或宽松 CORS 配置 | Candidate | 0.40 |
| Low | context | Bandit B105 | `django/conf/global_settings.py` | 212 | Possible hardcoded password: '' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/conf/global_settings.py` | 273 | Possible hardcoded password: '' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/contrib/auth/hashers.py` | 22 | Possible hardcoded password: '!' | Needs Review | 0.50 |
| Medium | context | Weak Cryptography | `django/contrib/auth/hashers.py` | 634 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/contrib/auth/hashers.py` | 676 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/contrib/auth/hashers.py` | 727 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/contrib/auth/hashers.py` | 773 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Low | context | Bandit B105 | `django/contrib/auth/management/commands/createsuperuser.py` | 21 | Possible hardcoded password: 'password' | Needs Review | 0.50 |
| Low | context | Bandit B105 | `django/contrib/auth/views.py` | 249 | Possible hardcoded password: '_password_reset_token' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/contrib/auth/views.py` | 261 | Possible hardcoded password: 'set-password' | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/contrib/gis/db/backends/postgis/operations.py` | 200 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `django/contrib/staticfiles/storage.py` | 92 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/core/cache/backends/filebased.py` | 132 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/core/cache/utils.py` | 7 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Low | context | Bandit B105 | `django/core/checks/security/base.py` | 22 | Possible hardcoded password: 'django-insecure-' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/db/backends/oracle/creation.py` | 286 | Possible hardcoded password: 'ALTER USER %(user)s IDENTIFIED BY "%(password)s"' | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/oracle/operations.py` | 672 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/backends/oracle/operations.py` | 676 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `django/db/backends/sqlite3/base.py` | 252 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/db/backends/sqlite3/base.py` | 262 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Low | context | Bandit B105 | `django/db/backends/sqlite3/introspection.py` | 522 | Possible hardcoded password: 'COLLATE' | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `django/db/backends/utils.py` | 259 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/db/models/functions/text.py` | 194 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/db/models/functions/text.py` | 276 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Bandit B608 | `django/db/models/sql/compiler.py` | 536 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/models/sql/compiler.py` | 763 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/models/sql/compiler.py` | 1682 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/models/sql/compiler.py` | 1705 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Medium | context | Bandit B608 | `django/db/models/sql/compiler.py` | 1862 | Possible SQL injection vector through string-based query construction. | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/middleware/csrf.py` | 33 | Possible hardcoded password: 'CSRF token missing.' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/middleware/csrf.py` | 332 | Possible hardcoded password: 'POST' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/middleware/csrf.py` | 354 | Possible hardcoded password: '' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/middleware/csrf.py` | 365 | Possible hardcoded password: '' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/middleware/csrf.py` | 374 | Possible hardcoded password: 'POST' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/template/defaulttags.py` | 73 | Possible hardcoded password: 'NOTPROVIDED' | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `django/template/loaders/cached.py` | 96 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Low | context | Bandit B105 | `django/template/smartif.py` | 164 | Possible hardcoded password: 'is' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/template/smartif.py` | 165 | Possible hardcoded password: 'is not' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/template/smartif.py` | 167 | Possible hardcoded password: 'not' | Candidate | 0.33 |
| Low | context | Bandit B105 | `django/template/smartif.py` | 168 | Possible hardcoded password: 'not in' | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `django/utils/cache.py` | 122 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/utils/cache.py` | 348 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/utils/cache.py` | 353 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `django/utils/cache.py` | 365 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Sensitive Data Exposure | `django/template/base.py` | 484 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `django/template/base.py` | 491 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `django/template/base.py` | 513 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `django/template/base.py` | 543 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |
| Medium | context | Sensitive Data Exposure | `django/template/base.py` | 581 | 敏感数据可能写入日志或错误响应 | Candidate | 0.33 |

## Finding Details

### 1. Use of weak SHA1 hash for security. Consider usedforsecurity=False

- Finding ID: `ddd5325356c1`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/contrib/auth/hashers.py:634`
- Scanner: bandit

```text
633         self._check_encode_args(password, salt)
634         hash = hashlib.sha1((salt + password).encode()).hexdigest()
635         return "%s$%s$%s" % (self.algorithm, salt, hash)
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/hashers.py:634 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-328: The product uses an algorithm that produces a digest (output value) that does not meet security expectations for a hash function that allows an adversary to reasonably determine the original input (pr |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/hashers.py:634 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-760: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product uses a predictable salt as part of the input.  Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CWE-759: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product does not also use a salt as part of the input. Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CWE-328: The product uses an algorithm that produces a digest (output value) that does not meet security expectations for a hash function that allows an adversary to reasonably determine the original input (pr |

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
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `bandit` 在 `django/contrib/auth/hashers.py:634` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/contrib/auth/hashers.py:634`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/ddd5325356c1_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 2. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `ec32ba0f6a12`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/contrib/auth/hashers.py:676`
- Scanner: bandit

```text
675         self._check_encode_args(password, salt)
676         hash = hashlib.md5((salt + password).encode()).hexdigest()
677         return "%s$%s$%s" % (self.algorithm, salt, hash)
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/hashers.py:676 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-1240: cryptographic primitive or algorithm with another in the next generation ("cryptographic agility"). Where possible, use wrappers to make the interfaces uniform. This will make it easier to upgrade to |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/hashers.py:676 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-760: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product uses a predictable salt as part of the input.  Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CWE-759: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product does not also use a salt as part of the input. Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CWE-1240: cryptographic primitive or algorithm with another in the next generation ("cryptographic agility"). Where possible, use wrappers to make the interfaces uniform. This will make it easier to upgrade to |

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
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `bandit` 在 `django/contrib/auth/hashers.py:676` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/contrib/auth/hashers.py:676`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/ec32ba0f6a12_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 3. Use of weak SHA1 hash for security. Consider usedforsecurity=False

- Finding ID: `6ce4c07e8537`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/contrib/auth/hashers.py:727`
- Scanner: bandit

```text
726             raise ValueError("salt must be empty.")
727         hash = hashlib.sha1(password.encode()).hexdigest()
728         return "sha1$$%s" % hash
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/hashers.py:727 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2021-25282: SQL injection in SaltStack Salt's eauth system allows remote attackers to execute arbitrary SQL via the wheel_async endpoint. Fixed in: 3002.5, 3003 Affected: SaltStack Salt |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/hashers.py:727 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-760: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product uses a predictable salt as part of the input.  Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CWE-759: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product does not also use a salt as part of the input. Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2021-25282: SQL injection in SaltStack Salt's eauth system allows remote attackers to execute arbitrary SQL via the wheel_async endpoint. Fixed in: 3002.5, 3003 Affected: SaltStack Salt |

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
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `bandit` 在 `django/contrib/auth/hashers.py:727` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/contrib/auth/hashers.py:727`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/6ce4c07e8537_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 4. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `a4e8605ee507`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/contrib/auth/hashers.py:773`
- Scanner: bandit

```text
772             raise ValueError("salt must be empty.")
773         return hashlib.md5(password.encode()).hexdigest()
774
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/hashers.py:773 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2021-25282: SQL injection in SaltStack Salt's eauth system allows remote attackers to execute arbitrary SQL via the wheel_async endpoint. Fixed in: 3002.5, 3003 Affected: SaltStack Salt |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/hashers.py:773 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-760: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product uses a predictable salt as part of the input.  Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CWE-759: The product uses a one-way cryptographic hash against an input that should not be reversible, such as a password, but the product does not also use a salt as part of the input. Mitigations: If a techn |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2021-25282: SQL injection in SaltStack Salt's eauth system allows remote attackers to execute arbitrary SQL via the wheel_async endpoint. Fixed in: 3002.5, 3003 Affected: SaltStack Salt |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.50 → 0.67 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 5. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `9448c68c13a8`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/contrib/staticfiles/storage.py:92`
- Scanner: bandit

```text
91             return None
92         md5 = hashlib.md5()
93         for chunk in content.chunks():
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/staticfiles/storage.py:92 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/staticfiles/storage.py:92 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 6. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `3235bb9433ed`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/core/cache/backends/filebased.py:132`
- Scanner: bandit

```text
131             self._dir,
132             "".join([hashlib.md5(key.encode()).hexdigest(), self.cache_suffix]),
133         )
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/filebased.py:132 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/filebased.py:132 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 7. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `91a8d1366e4f`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/core/cache/utils.py:7`
- Scanner: bandit

```text
6 def make_template_fragment_key(fragment_name, vary_on=None):
7     hasher = hashlib.md5()
8     if vary_on is not None:
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/utils.py:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/utils.py:7 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 8. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `d709762cb824`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/db/backends/sqlite3/base.py:252`
- Scanner: bandit

```text
251         create_deterministic_function(
252             "MD5", 1, none_guard(lambda x: hashlib.md5(x.encode()).hexdigest())
253         )
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/base.py:252 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/base.py:252 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. Use of weak SHA1 hash for security. Consider usedforsecurity=False

- Finding ID: `559f3c6dc2f8`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/db/backends/sqlite3/base.py:262`
- Scanner: bandit

```text
261         create_deterministic_function(
262             "SHA1", 1, none_guard(lambda x: hashlib.sha1(x.encode()).hexdigest())
263         )
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/base.py:262 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/base.py:262 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `0b5c07737dcf`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/db/backends/utils.py:259`
- Scanner: bandit

```text
258     """
259     h = hashlib.md5()
260     for arg in args:
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/utils.py:259 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/utils.py:259 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. Use of weak SHA1 hash for security. Consider usedforsecurity=False

- Finding ID: `40d32985148b`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/template/loaders/cached.py:96`
- Scanner: bandit

```text
95     def generate_hash(self, values):
96         return hashlib.sha1("|".join(values).encode()).hexdigest()
97
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/loaders/cached.py:96 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/loaders/cached.py:96 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `81f8d7cb76c0`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/utils/cache.py:122`
- Scanner: bandit

```text
121     if not response.streaming and response.content:
122         response.headers["ETag"] = quote_etag(hashlib.md5(response.content).hexdigest())
123     return response
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/cache.py:122 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/cache.py:122 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `4e312c46a5bc`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/utils/cache.py:348`
- Scanner: bandit

```text
347     """Return a cache key from the headers given in the header list."""
348     ctx = hashlib.md5()
349     for header in headerlist:
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/cache.py:348 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/cache.py:348 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `148195da2312`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/utils/cache.py:353`
- Scanner: bandit

```text
352             ctx.update(value.encode())
353     url = hashlib.md5(request.build_absolute_uri().encode("ascii"))
354     cache_key = "views.decorators.cache.cache_page.%s.%s.%s.%s" % (
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/cache.py:353 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/cache.py:353 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. Use of weak MD5 hash for security. Consider usedforsecurity=False

- Finding ID: `b7621552eb75`
- Category: Bandit B324
- Severity: High
- Confidence: High
- Location: `django/utils/cache.py:365`
- Scanner: bandit

```text
364     """Return a cache key for the header cache."""
365     url = hashlib.md5(request.build_absolute_uri().encode("ascii"))
366     cache_key = "views.decorators.cache.cache_header.%s.%s" % (
```

Scanner evidence: Bandit test `B324` (hashlib) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/cache.py:365 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B324` (hashlib) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/cache.py:365 |
| bandit | risky_sink | Supported | low | Bandit test `B324` (hashlib) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. subprocess call with shell=True identified, security issue.

- Finding ID: `ddd8e46c9cbb`
- Category: Bandit B602
- Severity: High
- Confidence: High
- Location: `scripts/manage_translations.py:84`
- Scanner: bandit

```text
83         stderr=PIPE,
84         shell=True,
85     )
86     num_changes = int(p.stdout.strip())
87     print("%d changed/added messages in '%s' catalog." % (num_changes, cat_name))
88 
89 
90 def update_catalogs(resources=None, languages=None):
```

Scanner evidence: Bandit test `B602` (subprocess_popen_with_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B602` (subprocess_popen_with_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:84 |
| bandit | risky_sink | Supported | low | Bandit test `B602` (subprocess_popen_with_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. 不安全反序列化可能触发代码执行

- Finding ID: `73358c900b3b`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:96`
- Scanner: rule-based-scanner

```text
value = pickle.loads(base64.b64decode(value.encode()))
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/db.py:96 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/db.py:96 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |
| 4 | safe_validation | verification | low | 0.50 → 0.50 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `rule-based-scanner` 在 `django/core/cache/backends/db.py:96` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/core/cache/backends/db.py:96`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/73358c900b3b_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 18. 不安全反序列化可能触发代码执行

- Finding ID: `1c00888aa56e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/cache/backends/filebased.py:36`
- Scanner: rule-based-scanner

```text
return pickle.loads(zlib.decompress(f.read()))
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/filebased.py:36 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CWE-502: tion and that the functions are safe. Explicitly define a final object() to prevent deserialization. Avoid having unnecessary types or gadgets (a sequence of instances and method invocations that can |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/filebased.py:36 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2021-21351: XStream deserialization vulnerability allows remote code execution via crafted XML payloads that instantiate arbitrary classes on the JVM. Fixed in: 1.4.16 Affected: XStream |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: tion and that the functions are safe. Explicitly define a final object() to prevent deserialization. Avoid having unnecessary types or gadgets (a sequence of instances and method invocations that can |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |
| 4 | safe_validation | verification | low | 0.50 → 0.50 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `rule-based-scanner` 在 `django/core/cache/backends/filebased.py:36` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/core/cache/backends/filebased.py:36`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/1c00888aa56e_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 19. 不安全反序列化可能触发代码执行

- Finding ID: `a43c9a9869d3`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/cache/backends/filebased.py:69`
- Scanner: rule-based-scanner

```text
previous_value = pickle.loads(zlib.decompress(f.read()))
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/filebased.py:69 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2021-21351: XStream deserialization vulnerability allows remote code execution via crafted XML payloads that instantiate arbitrary classes on the JVM. Fixed in: 1.4.16 Affected: XStream |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/filebased.py:69 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: tion and that the functions are safe. Explicitly define a final object() to prevent deserialization. Avoid having unnecessary types or gadgets (a sequence of instances and method invocations that can |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2021-21351: XStream deserialization vulnerability allows remote code execution via crafted XML payloads that instantiate arbitrary classes on the JVM. Fixed in: 1.4.16 Affected: XStream |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |
| 4 | safe_validation | verification | low | 0.50 → 0.50 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `rule-based-scanner` 在 `django/core/cache/backends/filebased.py:69` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/core/cache/backends/filebased.py:69`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/a43c9a9869d3_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 20. 不安全反序列化可能触发代码执行

- Finding ID: `65303ec51418`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/cache/backends/filebased.py:147`
- Scanner: rule-based-scanner

```text
exp = pickle.load(f)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/filebased.py:147 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CWE-502: tion and that the functions are safe. Explicitly define a final object() to prevent deserialization. Avoid having unnecessary types or gadgets (a sequence of instances and method invocations that can |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/filebased.py:147 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: tion and that the functions are safe. Explicitly define a final object() to prevent deserialization. Avoid having unnecessary types or gadgets (a sequence of instances and method invocations that can |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |
| 4 | safe_validation | verification | low | 0.50 → 0.50 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `rule-based-scanner` 在 `django/core/cache/backends/filebased.py:147` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/core/cache/backends/filebased.py:147`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/65303ec51418_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 21. 不安全反序列化可能触发代码执行

- Finding ID: `02e294ce3224`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/cache/backends/locmem.py:42`
- Scanner: rule-based-scanner

```text
return pickle.loads(pickled)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/locmem.py:42 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/locmem.py:42 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.33 → 0.50 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.50 → 0.50 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |
| 4 | safe_validation | verification | low | 0.50 → 0.50 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Low
- Rationale: 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。
- Risk adjustment: 暂不调整，等待人工或 LLM 复核。

Review evidence chain:

- 扫描器 `rule-based-scanner` 在 `django/core/cache/backends/locmem.py:42` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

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

- 候选风险位于 `django/core/cache/backends/locmem.py:42`。

Generated artifacts:

- `experiments/results/deep-5/20260716-deepseek-baseline3/targets/django-4.0.3-vulnerable/validation/02e294ce3224_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 22. 不安全反序列化可能触发代码执行

- Finding ID: `3cb8b0485dc8`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/cache/backends/locmem.py:72`
- Scanner: rule-based-scanner

```text
value = pickle.loads(pickled)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/locmem.py:72 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/locmem.py:72 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

### 23. 不安全反序列化可能触发代码执行

- Finding ID: `842b874877bd`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `django/core/serializers/base.py:26`
- Scanner: rule-based-scanner

```text
return pickle.loads(data)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/serializers/base.py:26 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/serializers/base.py:26 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

### 24. A Python source file contains bidirectional control characters ('\u200f').

- Finding ID: `5fd9f8437902`
- Category: Bandit B613
- Severity: High
- Confidence: Medium
- Location: `django/conf/locale/ar/formats.py:10`
- Scanner: bandit

```text
9 MONTH_DAY_FORMAT = "j F"
10 SHORT_DATE_FORMAT = "d‏/m‏/Y"
11 # SHORT_DATETIME_FORMAT =
```

Scanner evidence: Bandit test `B613` (trojansource) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/conf/locale/ar/formats.py:10 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B613` (trojansource) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/conf/locale/ar/formats.py:10 |
| bandit | risky_sink | Supported | low | Bandit test `B613` (trojansource) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. A Python source file contains bidirectional control characters ('\u200f').

- Finding ID: `5f5fb65e73c4`
- Category: Bandit B613
- Severity: High
- Confidence: Medium
- Location: `django/conf/locale/fa/formats.py:11`
- Scanner: bandit

```text
10 SHORT_DATE_FORMAT = "Y/n/j"
11 SHORT_DATETIME_FORMAT = "Y/n/j،‏ G:i"
12 FIRST_DAY_OF_WEEK = 6
```

Scanner evidence: Bandit test `B613` (trojansource) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/conf/locale/fa/formats.py:11 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B613` (trojansource) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/conf/locale/fa/formats.py:11 |
| bandit | risky_sink | Supported | low | Bandit test `B613` (trojansource) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. Potential XSS on mark_safe function.

- Finding ID: `a038a8a6c3db`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/helpers.py:151`
- Scanner: bandit

```text
150     def errors(self):
151         return mark_safe(
152             "\n".join(
153                 self.form[f].errors.as_ul()
154                 for f in self.fields
155                 if f not in self.readonly_fields
156             ).strip("\n")
157         )
158
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/helpers.py:151 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/helpers.py:151 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：classes(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `ecfefb24fb29`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/helpers.py:151`
- Scanner: bandit

```text
150     def errors(self):
151         return mark_safe(
152             "\n".join(
153                 self.form[f].errors.as_ul()
154                 for f in self.fields
155                 if f not in self.readonly_fields
156             ).strip("\n")
157         )
158
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/helpers.py:151 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/helpers.py:151 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：classes(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. Potential XSS on mark_safe function.

- Finding ID: `e73ff62a0503`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/helpers.py:181`
- Scanner: bandit

```text
180         return self.field.label_tag(
181             contents=mark_safe(contents),
182             attrs=attrs,
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/helpers.py:181 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/helpers.py:181 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：classes(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `c3c40284879b`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/helpers.py:181`
- Scanner: bandit

```text
180         return self.field.label_tag(
181             contents=mark_safe(contents),
182             attrs=attrs,
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/helpers.py:181 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/helpers.py:181 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：classes(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. Potential XSS on mark_safe function.

- Finding ID: `81a5a0df47b3`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/helpers.py:187`
- Scanner: bandit

```text
186     def errors(self):
187         return mark_safe(self.field.errors.as_ul())
188
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/helpers.py:187 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/helpers.py:187 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：classes(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `72d2cec87c84`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/helpers.py:187`
- Scanner: bandit

```text
186     def errors(self):
187         return mark_safe(self.field.errors.as_ul())
188
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/helpers.py:187 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/helpers.py:187 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：classes(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. Potential XSS on mark_safe function.

- Finding ID: `6d54abcf643a`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/options.py:355`
- Scanner: bandit

```text
354         try:
355             return mark_safe(self.empty_value_display)
356         except AttributeError:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/options.py:355 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/options.py:355 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：obj(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `980d021a7151`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/options.py:355`
- Scanner: bandit

```text
354         try:
355             return mark_safe(self.empty_value_display)
356         except AttributeError:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/options.py:355 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/options.py:355 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：obj(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. Potential XSS on mark_safe function.

- Finding ID: `93bf7e70dc90`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/options.py:357`
- Scanner: bandit

```text
356         except AttributeError:
357             return mark_safe(self.admin_site.empty_value_display)
358
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/options.py:357 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/options.py:357 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：obj(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `10ac76525bbf`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/options.py:357`
- Scanner: bandit

```text
356         except AttributeError:
357             return mark_safe(self.admin_site.empty_value_display)
358
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/options.py:357 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/options.py:357 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：obj(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `27ac9c234a8e`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/options.py:960`
- Scanner: bandit

```text
959 
960     @display(description=mark_safe('<input type="checkbox" id="action-toggle">'))
961     def action_checkbox(self, obj):
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/options.py:960 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/options.py:960 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：obj(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：db_field(function_parameter), request(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. Potential XSS on mark_safe function.

- Finding ID: `68d739d6e445`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:49`
- Scanner: bandit

```text
48             cl.get_query_string({PAGE_VAR: i}),
49             mark_safe(' class="end"' if i == cl.paginator.num_pages else ""),
50             i,
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:49 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `22d4027b3418`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:49`
- Scanner: bandit

```text
48             cl.get_query_string({PAGE_VAR: i}),
49             mark_safe(' class="end"' if i == cl.paginator.num_pages else ""),
50             i,
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:49 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `6020e4bc13c2`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:102`
- Scanner: bandit

```text
101                     "text": text,
102                     "class_attrib": mark_safe(' class="action-checkbox-column"'),
103                     "sortable": False,
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:102 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:102 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. Potential XSS on mark_safe function.

- Finding ID: `8b53af7e586a`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:240`
- Scanner: bandit

```text
239                     row_classes.append("nowrap")
240         row_class = mark_safe(' class="%s"' % " ".join(row_classes))
241         # If list_display_links not defined, add the link tag to the first field
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:240 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:240 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `36256d065743`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:240`
- Scanner: bandit

```text
239                     row_classes.append("nowrap")
240         row_class = mark_safe(' class="%s"' % " ".join(row_classes))
241         # If list_display_links not defined, add the link tag to the first field
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:240 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:240 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. Potential XSS on mark_safe function.

- Finding ID: `702704464408`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:288`
- Scanner: bandit

```text
287                 bf = form[field_name]
288                 result_repr = mark_safe(str(bf.errors) + str(bf))
289             yield format_html("<td{}>{}</td>", row_class, result_repr)
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:288 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:288 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `243b7ebdc0f5`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:288`
- Scanner: bandit

```text
287                 bf = form[field_name]
288                 result_repr = mark_safe(str(bf.errors) + str(bf))
289             yield format_html("<td{}>{}</td>", row_class, result_repr)
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:288 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:288 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. Potential XSS on mark_safe function.

- Finding ID: `36d13967c0dd`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:319`
- Scanner: bandit

```text
318             if form[cl.model._meta.pk.name].is_hidden:
319                 yield mark_safe(form[cl.model._meta.pk.name])
320
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:319 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:319 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `181addac33b9`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admin/templatetags/admin_list.py:319`
- Scanner: bandit

```text
318             if form[cl.model._meta.pk.name].is_hidden:
319                 yield mark_safe(form[cl.model._meta.pk.name])
320
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admin/templatetags/admin_list.py:319 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admin/templatetags/admin_list.py:319 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：i(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：cl(function_parameter), i(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. Potential XSS on mark_safe function.

- Finding ID: `1180f466ae34`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admindocs/utils.py:88`
- Scanner: bandit

```text
87     )
88     return mark_safe(parts["fragment"])
89
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admindocs/utils.py:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：docstring(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admindocs/utils.py:88 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：view_func(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：view_func(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：docstring(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `20250106298f`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/admindocs/utils.py:88`
- Scanner: bandit

```text
87     )
88     return mark_safe(parts["fragment"])
89
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/admindocs/utils.py:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：docstring(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/admindocs/utils.py:88 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：view_func(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：view_func(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：docstring(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. Potential XSS on mark_safe function.

- Finding ID: `28353726f45e`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/flatpages/views.py:67`
- Scanner: bandit

```text
66     # content in the first place).
67     f.title = mark_safe(f.title)
68     f.content = mark_safe(f.content)
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/flatpages/views.py:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/flatpages/views.py:67 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `40d28ca1f751`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/flatpages/views.py:67`
- Scanner: bandit

```text
66     # content in the first place).
67     f.title = mark_safe(f.title)
68     f.content = mark_safe(f.content)
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/flatpages/views.py:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/flatpages/views.py:67 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. Potential XSS on mark_safe function.

- Finding ID: `179f04f5b559`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/flatpages/views.py:68`
- Scanner: bandit

```text
67     f.title = mark_safe(f.title)
68     f.content = mark_safe(f.content)
69
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/flatpages/views.py:68 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/flatpages/views.py:68 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `bfd864cdd371`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/flatpages/views.py:68`
- Scanner: bandit

```text
67     f.title = mark_safe(f.title)
68     f.content = mark_safe(f.content)
69
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/flatpages/views.py:68 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/flatpages/views.py:68 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `f412cd56efbe`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/mysql/schema.py:60`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/mysql/schema.py:60 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/mysql/schema.py:60 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

### 53. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `4ec9751de501`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/mysql/schema.py:76`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/mysql/schema.py:76 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/mysql/schema.py:76 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `ba8917b48332`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/oracle/schema.py:108`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/oracle/schema.py:108 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/oracle/schema.py:108 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. SQL 查询疑似通过字符串拼接构造

- Finding ID: `b4723893116d`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/postgis/operations.py:330`
- Scanner: rule-based-scanner

```text
cursor.execute("SELECT %s()" % func)
```

Scanner evidence: 规则 `python-sql-string-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/postgis/operations.py:330 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/postgis/operations.py:330 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. SQL 查询疑似通过字符串拼接构造

- Finding ID: `143c136f0457`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/spatialite/operations.py:151`
- Scanner: rule-based-scanner

```text
cursor.execute("SELECT %s" % func)
```

Scanner evidence: 规则 `python-sql-string-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/spatialite/operations.py:151 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/spatialite/operations.py:151 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `6196d35559f0`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/spatialite/schema.py:88`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/spatialite/schema.py:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/spatialite/schema.py:88 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `d6c5dd7c368d`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/db/backends/spatialite/schema.py:119`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/db/backends/spatialite/schema.py:119 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/db/backends/spatialite/schema.py:119 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. 发现危险动态执行函数

- Finding ID: `a5b82a91b940`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/contrib/gis/serializers/geojson.py:63`
- Scanner: rule-based-scanner

```text
data["geometry"] = eval(self._geometry.geojson)
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/gis/serializers/geojson.py:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/gis/serializers/geojson.py:63 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. Use of possibly insecure function - consider using safer ast.literal_eval.

- Finding ID: `f08c645612f4`
- Category: Bandit B307
- Severity: Medium
- Confidence: High
- Location: `django/contrib/gis/serializers/geojson.py:63`
- Scanner: bandit

```text
62                 self._geometry.transform(self._cts[self._geometry.srid])
63             data["geometry"] = eval(self._geometry.geojson)
64         else:
```

Scanner evidence: Bandit test `B307` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/gis/serializers/geojson.py:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B307` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/gis/serializers/geojson.py:63 |
| bandit | risky_sink | Supported | low | Bandit test `B307` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. Potential XSS on mark_safe function.

- Finding ID: `2bcd6ee41f71`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/humanize/templatetags/humanize.py:61`
- Scanner: bandit

```text
60     # Mark value safe so i18n does not break with <sup> or <sub> see #19988
61     return mark_safe(value)
62
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/humanize/templatetags/humanize.py:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/humanize/templatetags/humanize.py:61 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `aa1b1791932a`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/humanize/templatetags/humanize.py:61`
- Scanner: bandit

```text
60     # Mark value safe so i18n does not break with <sup> or <sub> see #19988
61     return mark_safe(value)
62
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/humanize/templatetags/humanize.py:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/humanize/templatetags/humanize.py:61 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. Potential XSS on mark_safe function.

- Finding ID: `174ea4259393`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/contrib/messages/storage/cookie.py:38`
- Scanner: bandit

```text
37                 if obj[1]:
38                     obj[3] = mark_safe(obj[3])
39                 return Message(*obj[2:])
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/messages/storage/cookie.py:38 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/messages/storage/cookie.py:38 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `6777504bdae6`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/contrib/messages/storage/cookie.py:38`
- Scanner: bandit

```text
37                 if obj[1]:
38                     obj[3] = mark_safe(obj[3])
39                 return Message(*obj[2:])
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/messages/storage/cookie.py:38 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/messages/storage/cookie.py:38 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected.

- Finding ID: `deb3ec3fd73c`
- Category: Bandit B310
- Severity: Medium
- Confidence: High
- Location: `django/contrib/sitemaps/__init__.py:29`
- Scanner: bandit

```text
28     params = urlencode({"sitemap": sitemap_full_url})
29     urlopen("%s?%s" % (ping_url, params))
30
```

Scanner evidence: Bandit test `B310` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/sitemaps/__init__.py:29 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B310` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/sitemaps/__init__.py:29 |
| bandit | risky_sink | Supported | low | Bandit test `B310` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `ab85df1a81c6`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/contrib/sites/management.py:47`
- Scanner: rule-based-scanner

```text
cursor.execute(command)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/sites/management.py:47 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/sites/management.py:47 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `8c1c0c8a2aa9`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/cache/backends/db.py:96`
- Scanner: bandit

```text
95                 value = connection.ops.process_clob(value)
96                 value = pickle.loads(base64.b64decode(value.encode()))
97                 result[key_map.get(key)] = value
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:96 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:96 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. SQL 查询疑似通过字符串拼接构造

- Finding ID: `9a611cff1650`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:121`
- Scanner: rule-based-scanner

```text
cursor.execute("SELECT COUNT(*) FROM %s" % table)
```

Scanner evidence: 规则 `python-sql-string-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/db.py:121 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/db.py:121 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. SQL 查询疑似通过字符串拼接构造

- Finding ID: `f1c41fefdb01`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:285`
- Scanner: rule-based-scanner

```text
cursor.execute("DELETE FROM %s" % table)
```

Scanner evidence: 规则 `python-sql-string-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/db.py:285 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/db.py:285 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `e2da1ffcd715`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/cache/backends/filebased.py:36`
- Scanner: bandit

```text
35                 if not self._is_expired(f):
36                     return pickle.loads(zlib.decompress(f.read()))
37         except FileNotFoundError:
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/filebased.py:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/filebased.py:36 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `e7e105664aa3`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/cache/backends/filebased.py:69`
- Scanner: bandit

```text
68                     else:
69                         previous_value = pickle.loads(zlib.decompress(f.read()))
70                         f.seek(0)
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/filebased.py:69 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/filebased.py:69 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `f68eb52c08eb`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/cache/backends/filebased.py:147`
- Scanner: bandit

```text
146         try:
147             exp = pickle.load(f)
148         except EOFError:
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/filebased.py:147 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/filebased.py:147 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `c495a5be2beb`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/cache/backends/locmem.py:42`
- Scanner: bandit

```text
41             self._cache.move_to_end(key, last=False)
42         return pickle.loads(pickled)
43
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/locmem.py:42 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/locmem.py:42 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `ff0147a93922`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/cache/backends/locmem.py:72`
- Scanner: bandit

```text
71             pickled = self._cache[key]
72             value = pickle.loads(pickled)
73             new_value = value + delta
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/locmem.py:72 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/locmem.py:72 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `14b4bf5d4054`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/core/management/commands/createcachetable.py:120`
- Scanner: rule-based-scanner

```text
curs.execute(full_statement)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/management/commands/createcachetable.py:120 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/management/commands/createcachetable.py:120 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `56133244df61`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/core/management/commands/createcachetable.py:127`
- Scanner: rule-based-scanner

```text
curs.execute(statement)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/management/commands/createcachetable.py:127 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/management/commands/createcachetable.py:127 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `67336b0cda25`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/core/management/commands/loaddata.py:137`
- Scanner: rule-based-scanner

```text
cursor.execute(line)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/management/commands/loaddata.py:137 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/management/commands/loaddata.py:137 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. 发现危险动态执行函数

- Finding ID: `e7afe2d04e80`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/core/management/commands/shell.py:78`
- Scanner: rule-based-scanner

```text
exec(compile(pythonrc_code, pythonrc, "exec"), imported_objects)
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/management/commands/shell.py:78 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/management/commands/shell.py:78 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. Use of exec detected.

- Finding ID: `581815bc7500`
- Category: Bandit B102
- Severity: Medium
- Confidence: High
- Location: `django/core/management/commands/shell.py:78`
- Scanner: bandit

```text
77                 try:
78                     exec(compile(pythonrc_code, pythonrc, "exec"), imported_objects)
79                 except Exception:
```

Scanner evidence: Bandit test `B102` (exec_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/commands/shell.py:78 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B102` (exec_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/commands/shell.py:78 |
| bandit | risky_sink | Supported | low | Bandit test `B102` (exec_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. 发现危险动态执行函数

- Finding ID: `91c91605e67c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/core/management/commands/shell.py:117`
- Scanner: rule-based-scanner

```text
exec(options["command"], globals())
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/management/commands/shell.py:117 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/management/commands/shell.py:117 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. Use of exec detected.

- Finding ID: `56a610af58c8`
- Category: Bandit B102
- Severity: Medium
- Confidence: High
- Location: `django/core/management/commands/shell.py:117`
- Scanner: bandit

```text
116         if options["command"]:
117             exec(options["command"], globals())
118             return
```

Scanner evidence: Bandit test `B102` (exec_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/commands/shell.py:117 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B102` (exec_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/commands/shell.py:117 |
| bandit | risky_sink | Supported | low | Bandit test `B102` (exec_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. 发现危险动态执行函数

- Finding ID: `64f13b358265`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/core/management/commands/shell.py:127`
- Scanner: rule-based-scanner

```text
exec(sys.stdin.read(), globals())
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/management/commands/shell.py:127 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/management/commands/shell.py:127 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. Use of exec detected.

- Finding ID: `e604cd9fa85b`
- Category: Bandit B102
- Severity: Medium
- Confidence: High
- Location: `django/core/management/commands/shell.py:127`
- Scanner: bandit

```text
126         ):
127             exec(sys.stdin.read(), globals())
128             return
```

Scanner evidence: Bandit test `B102` (exec_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/commands/shell.py:127 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B102` (exec_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/commands/shell.py:127 |
| bandit | risky_sink | Supported | low | Bandit test `B102` (exec_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected.

- Finding ID: `e4e3b5b90dc9`
- Category: Bandit B310
- Severity: Medium
- Confidence: High
- Location: `django/core/management/templates.py:309`
- Scanner: bandit

```text
308         try:
309             the_path, info = urlretrieve(url, os.path.join(tempdir, filename))
310         except OSError as e:
```

Scanner evidence: Bandit test `B310` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/templates.py:309 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B310` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/templates.py:309 |
| bandit | risky_sink | Supported | low | Bandit test `B310` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue.

- Finding ID: `0de53948b894`
- Category: Bandit B301
- Severity: Medium
- Confidence: High
- Location: `django/core/serializers/base.py:26`
- Scanner: bandit

```text
25     def loads(self, data):
26         return pickle.loads(data)
27
```

Scanner evidence: Bandit test `B301` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/serializers/base.py:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B301` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/serializers/base.py:26 |
| bandit | risky_sink | Supported | low | Bandit test `B301` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. Using xml.dom.pulldom.parse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.dom.pulldom.parse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called

- Finding ID: `8d7f80c9bd45`
- Category: Bandit B319
- Severity: Medium
- Confidence: High
- Location: `django/core/serializers/xml_serializer.py:189`
- Scanner: bandit

```text
188         self.handle_forward_references = options.pop("handle_forward_references", False)
189         self.event_stream = pulldom.parse(self.stream, self._make_parser())
190         self.db = using
```

Scanner evidence: Bandit test `B319` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/serializers/xml_serializer.py:189 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B319` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/serializers/xml_serializer.py:189 |
| bandit | risky_sink | Supported | low | Bandit test `B319` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `a97ef189c702`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/base/operations.py:442`
- Scanner: rule-based-scanner

```text
cursor.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/base/operations.py:442 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/base/operations.py:442 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `a061abba15fb`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/base/schema.py:157`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/base/schema.py:157 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/base/schema.py:157 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `ada18031dc9d`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/base/schema.py:496`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/base/schema.py:496 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/base/schema.py:496 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `3f3f3f821b9a`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/base/schema.py:683`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/base/schema.py:683 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/base/schema.py:683 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `7f0d95418fc8`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/base/schema.py:1689`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/base/schema.py:1689 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/base/schema.py:1689 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `7633e082ab46`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/oracle/creation.py:330`
- Scanner: rule-based-scanner

```text
cursor.execute(stmt)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/oracle/creation.py:330 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/oracle/creation.py:330 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `d187e3a7999e`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/postgresql/schema.py:247`
- Scanner: rule-based-scanner

```text
self.execute(like_index_statement)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/postgresql/schema.py:247 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/postgresql/schema.py:247 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 94. SQL 查询疑似通过字符串拼接构造

- Finding ID: `ba8cb2a36282`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/sqlite3/introspection.py:177`
- Scanner: rule-based-scanner

```text
cursor.execute("SELECT sql FROM sqlite_master WHERE tbl_name = %s", [table])
```

Scanner evidence: 规则 `python-sql-string-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/sqlite3/introspection.py:177 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/sqlite3/introspection.py:177 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-string-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 95. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `6297e4b969e1`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/sqlite3/schema.py:349`
- Scanner: rule-based-scanner

```text
self.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/sqlite3/schema.py:349 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/sqlite3/schema.py:349 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 96. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `d85930703b85`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/db/backends/utils.py:87`
- Scanner: rule-based-scanner

```text
return self.cursor.execute(sql)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/utils.py:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/utils.py:87 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 97. Potential XSS on mark_safe function.

- Finding ID: `a45b5dcadf0e`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/forms/forms.py:317`
- Scanner: bandit

```text
316                 output.append(str_hidden)
317         return mark_safe("\n".join(output))
318
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/forms.py:317 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/forms.py:317 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 98. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `f18c34e4aeaa`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/forms/forms.py:317`
- Scanner: bandit

```text
316                 output.append(str_hidden)
317         return mark_safe("\n".join(output))
318
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/forms.py:317 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/forms.py:317 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 99. Potential XSS on mark_safe function.

- Finding ID: `6b986658e09d`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/forms/forms.py:343`
- Scanner: bandit

```text
342                     )
343                     errors_str = mark_safe(errors_str)
344                 fields.append((bf, errors_str))
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/forms.py:343 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/forms.py:343 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 100. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `3dfca4f166e3`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/forms/forms.py:343`
- Scanner: bandit

```text
342                     )
343                     errors_str = mark_safe(errors_str)
344                 fields.append((bf, errors_str))
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/forms.py:343 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/forms.py:343 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 101. Potential XSS on mark_safe function.

- Finding ID: `dadfa57095cf`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/forms/utils.py:52`
- Scanner: bandit

```text
51     def render(self, template_name=None, context=None, renderer=None):
52         return mark_safe(
53             (renderer or self.renderer).render(
54                 template_name or self.template_name,
55                 context or self.get_context(),
56             )
57         )
58
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/utils.py:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/utils.py:52 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 102. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `1c9c20296670`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/forms/utils.py:52`
- Scanner: bandit

```text
51     def render(self, template_name=None, context=None, renderer=None):
52         return mark_safe(
53             (renderer or self.renderer).render(
54                 template_name or self.template_name,
55                 context or self.get_context(),
56             )
57         )
58
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/utils.py:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/utils.py:52 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 103. Potential XSS on mark_safe function.

- Finding ID: `051bf737d43b`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/forms/widgets.py:94`
- Scanner: bandit

```text
93     def render(self):
94         return mark_safe(
95             "\n".join(
96                 chain.from_iterable(
97                     getattr(self, "render_" + name)() for name in MEDIA_TYPES
98                 )
99             )
100         )
101
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/widgets.py:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/widgets.py:94 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 104. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `59f3984c7ecf`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/forms/widgets.py:94`
- Scanner: bandit

```text
93     def render(self):
94         return mark_safe(
95             "\n".join(
96                 chain.from_iterable(
97                     getattr(self, "render_" + name)() for name in MEDIA_TYPES
98                 )
99             )
100         )
101
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/widgets.py:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/widgets.py:94 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 105. Potential XSS on mark_safe function.

- Finding ID: `abc2ba902161`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/forms/widgets.py:281`
- Scanner: bandit

```text
280             renderer = get_default_renderer()
281         return mark_safe(renderer.render(template_name, context))
282
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/widgets.py:281 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/widgets.py:281 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 106. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `f2db25aa4bd0`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/forms/widgets.py:281`
- Scanner: bandit

```text
280             renderer = get_default_renderer()
281         return mark_safe(renderer.render(template_name, context))
282
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/forms/widgets.py:281 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/forms/widgets.py:281 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 107. SQL 查询通过 f-string 插值构造

- Finding ID: `1d65d3264801`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `django/middleware/csrf.py:336`
- Scanner: rule-based-scanner

```text
return f"CSRF token from {token_source} {reason}."
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/middleware/csrf.py:336 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/middleware/csrf.py:336 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 108. 疑似硬编码密钥或口令

- Finding ID: `1895107680f8`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `django/template/base.py:653`
- Scanner: rule-based-scanner

```text
>>> token = 'variable|default:"Default value"|date:"Y-m-d"'
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/base.py:653 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/base.py:653 |
| rule-based-scanner | secret_shape | Supported | low | 规则 `hardcoded-secret-generic` 命中了高风险代码模式。 |
| rule-based-scanner | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 109. Potential XSS on mark_safe function.

- Finding ID: `c65b7d7d14c9`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:731`
- Scanner: bandit

```text
730                 if not lookup:
731                     arg_vals.append(mark_safe(arg))
732                 else:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:731 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:731 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 110. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `6dce6ad3a15c`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:731`
- Scanner: bandit

```text
730                 if not lookup:
731                     arg_vals.append(mark_safe(arg))
732                 else:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:731 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:731 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 111. Potential XSS on mark_safe function.

- Finding ID: `d8aab486570d`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:741`
- Scanner: bandit

```text
740             if getattr(func, "is_safe", False) and isinstance(obj, SafeData):
741                 obj = mark_safe(new_obj)
742             else:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:741 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:741 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 112. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `8a84f9c0dcdb`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:741`
- Scanner: bandit

```text
740             if getattr(func, "is_safe", False) and isinstance(obj, SafeData):
741                 obj = mark_safe(new_obj)
742             else:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:741 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:741 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 113. Potential XSS on mark_safe function.

- Finding ID: `64ec9a47a337`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:827`
- Scanner: bandit

```text
826             try:
827                 self.literal = mark_safe(unescape_string_literal(var))
828             except ValueError:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:827 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:827 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 114. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `6273a378adee`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:827`
- Scanner: bandit

```text
826             try:
827                 self.literal = mark_safe(unescape_string_literal(var))
828             except ValueError:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:827 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:827 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 115. Potential XSS on mark_safe function.

- Finding ID: `cf71fee5e967`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:849`
- Scanner: bandit

```text
848             msgid = value.replace("%", "%%")
849             msgid = mark_safe(msgid) if is_safe else msgid
850             if self.message_context:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:849 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:849 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 116. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `f66ad37702b3`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:849`
- Scanner: bandit

```text
848             msgid = value.replace("%", "%%")
849             msgid = mark_safe(msgid) if is_safe else msgid
850             if self.message_context:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:849 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:849 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 117. Potential XSS on mark_safe function.

- Finding ID: `26c51d0daf6f`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/base.py:1000`
- Scanner: bandit

```text
999     def render(self, context):
1000         return SafeString("".join([node.render_annotated(context) for node in self]))
1001
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/base.py:1000 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/base.py:1000 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 118. Potential XSS on mark_safe function.

- Finding ID: `16b37d512cee`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:48`
- Scanner: bandit

```text
47         ):
48             return mark_safe(func(*args, **kwargs))
49         return func(*args, **kwargs)
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:48 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 119. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `e5e23407587e`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:48`
- Scanner: bandit

```text
47         ):
48             return mark_safe(func(*args, **kwargs))
49         return func(*args, **kwargs)
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:48 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 120. Potential XSS on mark_safe function.

- Finding ID: `7f895aeaa6b2`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:175`
- Scanner: bandit

```text
174     if not m and p < 0:
175         return mark_safe(
176             formats.number_format(
177                 "%d" % (int(d)),
178                 0,
179                 use_l10n=use_l10n,
180                 force_grouping=force_grouping,
181             )
182         )
183
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:175 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:175 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 121. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `a052264e23f8`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:175`
- Scanner: bandit

```text
174     if not m and p < 0:
175         return mark_safe(
176             formats.number_format(
177                 "%d" % (int(d)),
178                 0,
179                 use_l10n=use_l10n,
180                 force_grouping=force_grouping,
181             )
182         )
183
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:175 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:175 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 122. Potential XSS on mark_safe function.

- Finding ID: `45400f8824f6`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:202`
- Scanner: bandit

```text
201     number = "".join(reversed(digits))
202     return mark_safe(
203         formats.number_format(
204             number,
205             abs(p),
206             use_l10n=use_l10n,
207             force_grouping=force_grouping,
208         )
209     )
210
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:202 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:202 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 123. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `a93c19b1b9a1`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:202`
- Scanner: bandit

```text
201     number = "".join(reversed(digits))
202     return mark_safe(
203         formats.number_format(
204             number,
205             abs(p),
206             use_l10n=use_l10n,
207             force_grouping=force_grouping,
208         )
209     )
210
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:202 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:202 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 124. Potential XSS on mark_safe function.

- Finding ID: `6c89b65cd603`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:233`
- Scanner: bandit

```text
232             lines[i] = ("%0" + width + "d. %s") % (i + 1, escape(line))
233     return mark_safe("\n".join(lines))
234
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:233 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:233 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 125. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `3ecb85bbad8f`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:233`
- Scanner: bandit

```text
232             lines[i] = ("%0" + width + "d. %s") % (i + 1, escape(line))
233     return mark_safe("\n".join(lines))
234
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:233 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:233 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 126. Potential XSS on mark_safe function.

- Finding ID: `234a5a30310c`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:374`
- Scanner: bandit

```text
373     """Convert URLs in plain text into clickable links."""
374     return mark_safe(_urlize(value, nofollow=True, autoescape=autoescape))
375
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:374 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:374 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 127. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `42ad0c3e6650`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:374`
- Scanner: bandit

```text
373     """Convert URLs in plain text into clickable links."""
374     return mark_safe(_urlize(value, nofollow=True, autoescape=autoescape))
375
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:374 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:374 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 128. Potential XSS on mark_safe function.

- Finding ID: `9b5cd86df097`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:386`
- Scanner: bandit

```text
385     """
386     return mark_safe(
387         _urlize(value, trim_url_limit=int(limit), nofollow=True, autoescape=autoescape)
388     )
389
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:386 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:386 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 129. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `2f09891284e6`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:386`
- Scanner: bandit

```text
385     """
386     return mark_safe(
387         _urlize(value, trim_url_limit=int(limit), nofollow=True, autoescape=autoescape)
388     )
389
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:386 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:386 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 130. Potential XSS on mark_safe function.

- Finding ID: `33ca5ccaec74`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:433`
- Scanner: bandit

```text
432     if safe and arg != ";":
433         return mark_safe(value)
434     return value
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:433 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:433 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 131. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `0534e452585c`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:433`
- Scanner: bandit

```text
432     if safe and arg != ";":
433         return mark_safe(value)
434     return value
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:433 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:433 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 132. Potential XSS on mark_safe function.

- Finding ID: `418aede3ed76`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:469`
- Scanner: bandit

```text
468     autoescape = autoescape and not isinstance(value, SafeData)
469     return mark_safe(linebreaks(value, autoescape))
470
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:469 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:469 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 133. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `53fbab4b78b8`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:469`
- Scanner: bandit

```text
468     autoescape = autoescape and not isinstance(value, SafeData)
469     return mark_safe(linebreaks(value, autoescape))
470
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:469 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:469 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 134. Potential XSS on mark_safe function.

- Finding ID: `5d210e9e5f77`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:483`
- Scanner: bandit

```text
482         value = escape(value)
483     return mark_safe(value.replace("\n", "<br>"))
484
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:483 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:483 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 135. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `02eb69461dec`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:483`
- Scanner: bandit

```text
482         value = escape(value)
483     return mark_safe(value.replace("\n", "<br>"))
484
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:483 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:483 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 136. Potential XSS on mark_safe function.

- Finding ID: `01e46dd3ad22`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:490`
- Scanner: bandit

```text
489     """Mark the value as a string that should not be auto-escaped."""
490     return mark_safe(value)
491
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:490 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:490 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 137. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `efd99877cfa6`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:490`
- Scanner: bandit

```text
489     """Mark the value as a string that should not be auto-escaped."""
490     return mark_safe(value)
491
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:490 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:490 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 138. Potential XSS on mark_safe function.

- Finding ID: `ba6304c8c599`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:500`
- Scanner: bandit

```text
499     """
500     return [mark_safe(obj) for obj in value]
501
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:500 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:500 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 139. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `3fb6ebe3d3c1`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:500`
- Scanner: bandit

```text
499     """
500     return [mark_safe(obj) for obj in value]
501
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:500 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:500 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 140. Potential XSS on mark_safe function.

- Finding ID: `7f1caf6387ce`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:595`
- Scanner: bandit

```text
594         return value
595     return mark_safe(data)
596
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:595 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:595 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 141. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `d19bfdc07f76`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:595`
- Scanner: bandit

```text
594         return value
595     return mark_safe(data)
596
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:595 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:595 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 142. Potential XSS on mark_safe function.

- Finding ID: `8a0ba9d45e23`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:717`
- Scanner: bandit

```text
716 
717     return mark_safe(list_formatter(value))
718
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:717 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:717 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 143. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `ce555e3b4bc0`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaultfilters.py:717`
- Scanner: bandit

```text
716 
717     return mark_safe(list_formatter(value))
718
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:717 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:717 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 144. Potential XSS on mark_safe function.

- Finding ID: `28a96018c813`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaulttags.py:55`
- Scanner: bandit

```text
54         if self.setting:
55             return mark_safe(output)
56         else:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaulttags.py:55 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaulttags.py:55 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 145. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `994f39cc2f3e`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaulttags.py:55`
- Scanner: bandit

```text
54         if self.setting:
55             return mark_safe(output)
56         else:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaulttags.py:55 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaulttags.py:55 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 146. Potential XSS on mark_safe function.

- Finding ID: `71f1dc291a77`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/defaulttags.py:245`
- Scanner: bandit

```text
244                     context.pop()
245         return mark_safe("".join(nodelist))
246
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaulttags.py:245 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaulttags.py:245 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 147. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `d0d68f75c522`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/defaulttags.py:245`
- Scanner: bandit

```text
244                     context.pop()
245         return mark_safe("".join(nodelist))
246
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaulttags.py:245 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaulttags.py:245 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 148. 发现危险动态执行函数

- Finding ID: `4d93154a0715`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/template/defaulttags.py:877`
- Scanner: rule-based-scanner

```text
def eval(self, context):
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/defaulttags.py:877 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/defaulttags.py:877 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 149. Potential XSS on mark_safe function.

- Finding ID: `ef53245e8629`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/template/loader_tags.py:79`
- Scanner: bandit

```text
78         ):
79             return mark_safe(self.render(self.context))
80         return ""
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/loader_tags.py:79 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/loader_tags.py:79 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 150. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `1a0e15ee4425`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/template/loader_tags.py:79`
- Scanner: bandit

```text
78         ):
79             return mark_safe(self.render(self.context))
80         return ""
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/loader_tags.py:79 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/loader_tags.py:79 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 151. 发现危险动态执行函数

- Finding ID: `2248a67af941`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/template/smartif.py:58`
- Scanner: rule-based-scanner

```text
def eval(self, context):
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/smartif.py:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/smartif.py:58 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 152. 发现危险动态执行函数

- Finding ID: `cda58f33bb87`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/template/smartif.py:84`
- Scanner: rule-based-scanner

```text
def eval(self, context):
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/smartif.py:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/smartif.py:84 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 153. 发现危险动态执行函数

- Finding ID: `c0f0ccc9e370`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `django/template/smartif.py:137`
- Scanner: rule-based-scanner

```text
def eval(self, context):
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/smartif.py:137 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/smartif.py:137 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 154. Potential XSS on mark_safe function.

- Finding ID: `0170356accde`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/templatetags/i18n.py:95`
- Scanner: bandit

```text
94         value = value.replace("%%", "%")
95         value = mark_safe(value) if is_safe else value
96         if self.asvar:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/templatetags/i18n.py:95 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/templatetags/i18n.py:95 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 155. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `d04014171968`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/templatetags/i18n.py:95`
- Scanner: bandit

```text
94         value = value.replace("%%", "%")
95         value = mark_safe(value) if is_safe else value
96         if self.asvar:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/templatetags/i18n.py:95 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/templatetags/i18n.py:95 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 156. Potential XSS on mark_safe function.

- Finding ID: `f3a624335c26`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:40`
- Scanner: bandit

```text
39     """
40     return mark_safe(html.escape(str(text)))
41
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:40 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 157. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `0602248993d3`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:40`
- Scanner: bandit

```text
39     """
40     return mark_safe(html.escape(str(text)))
41
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:40 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 158. Potential XSS on mark_safe function.

- Finding ID: `96ca5d2936ef`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:65`
- Scanner: bandit

```text
64     """Hex encode characters for use in JavaScript strings."""
65     return mark_safe(str(value).translate(_js_escapes))
66
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:65 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:65 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 159. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `5ff39b69e3e8`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:65`
- Scanner: bandit

```text
64     """Hex encode characters for use in JavaScript strings."""
65     return mark_safe(str(value).translate(_js_escapes))
66
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:65 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:65 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 160. Potential XSS on mark_safe function.

- Finding ID: `7719df47d029`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:87`
- Scanner: bandit

```text
86         element_id,
87         mark_safe(json_str),
88     )
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:87 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 161. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `aa45475ec7f3`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:87`
- Scanner: bandit

```text
86         element_id,
87         mark_safe(json_str),
88     )
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:87 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 162. Potential XSS on mark_safe function.

- Finding ID: `473957563fde`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:114`
- Scanner: bandit

```text
113     kwargs_safe = {k: conditional_escape(v) for (k, v) in kwargs.items()}
114     return mark_safe(format_string.format(*args_safe, **kwargs_safe))
115
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:114 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:114 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 163. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `13fe272d5b29`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:114`
- Scanner: bandit

```text
113     kwargs_safe = {k: conditional_escape(v) for (k, v) in kwargs.items()}
114     return mark_safe(format_string.format(*args_safe, **kwargs_safe))
115
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:114 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:114 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 164. Potential XSS on mark_safe function.

- Finding ID: `8a13fcd72321`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:131`
- Scanner: bandit

```text
130     """
131     return mark_safe(
132         conditional_escape(sep).join(
133             format_html(format_string, *args) for args in args_generator
134         )
135     )
136
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:131 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:131 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 165. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `55b6aa1996b7`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:131`
- Scanner: bandit

```text
130     """
131     return mark_safe(
132         conditional_escape(sep).join(
133             format_html(format_string, *args) for args in args_generator
134         )
135     )
136
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:131 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:131 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 166. Potential XSS on mark_safe function.

- Finding ID: `90630c4f5968`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:345`
- Scanner: bandit

```text
344                 middle = '<a href="%s"%s>%s</a>' % (escape(url), nofollow_attr, trimmed)
345                 words[i] = mark_safe("%s%s%s" % (lead, middle, trail))
346             else:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:345 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:345 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 167. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `2e16ea4ba6cc`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:345`
- Scanner: bandit

```text
344                 middle = '<a href="%s"%s>%s</a>' % (escape(url), nofollow_attr, trimmed)
345                 words[i] = mark_safe("%s%s%s" % (lead, middle, trail))
346             else:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:345 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:345 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 168. Potential XSS on mark_safe function.

- Finding ID: `f64d9efdd2f7`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:348`
- Scanner: bandit

```text
347                 if safe_input:
348                     words[i] = mark_safe(word)
349                 elif autoescape:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:348 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:348 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 169. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `1478fc6bce12`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:348`
- Scanner: bandit

```text
347                 if safe_input:
348                     words[i] = mark_safe(word)
349                 elif autoescape:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:348 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:348 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 170. Potential XSS on mark_safe function.

- Finding ID: `ddff8f86a3ea`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:352`
- Scanner: bandit

```text
351         elif safe_input:
352             words[i] = mark_safe(word)
353         elif autoescape:
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:352 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:352 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 171. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `e85d5f3d4550`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:352`
- Scanner: bandit

```text
351         elif safe_input:
352             words[i] = mark_safe(word)
353         elif autoescape:
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:352 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:352 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 172. Potential XSS on mark_safe function.

- Finding ID: `072c0fee0d4a`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:382`
- Scanner: bandit

```text
381     klass_str = klass.__str__
382     klass.__str__ = lambda self: mark_safe(klass_str(self))
383     klass.__html__ = lambda self: str(self)
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:382 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:382 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 173. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `d13ed5cb3729`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/html.py:382`
- Scanner: bandit

```text
381     klass_str = klass.__str__
382     klass.__str__ = lambda self: mark_safe(klass_str(self))
383     klass.__html__ = lambda self: str(self)
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/html.py:382 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/html.py:382 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 174. Potential XSS on mark_safe function.

- Finding ID: `e4307d12f025`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/numberformat.py:35`
- Scanner: bandit

```text
34     if isinstance(number, int) and not use_grouping and not decimal_pos:
35         return mark_safe(number)
36     # sign
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/numberformat.py:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/numberformat.py:35 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 175. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `aa88226ed5a9`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/numberformat.py:35`
- Scanner: bandit

```text
34     if isinstance(number, int) and not use_grouping and not decimal_pos:
35         return mark_safe(number)
36     # sign
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/numberformat.py:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/numberformat.py:35 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 176. Potential XSS on mark_safe function.

- Finding ID: `8b74fe090058`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/translation/trans_real.py:384`
- Scanner: bandit

```text
383     if isinstance(message, SafeData):
384         return mark_safe(result)
385
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/translation/trans_real.py:384 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/translation/trans_real.py:384 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 177. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `82cb42bc0e49`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/translation/trans_real.py:384`
- Scanner: bandit

```text
383     if isinstance(message, SafeData):
384         return mark_safe(result)
385
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/translation/trans_real.py:384 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/translation/trans_real.py:384 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 178. Potential XSS on mark_safe function.

- Finding ID: `a7f5d717f19a`
- Category: Bandit B703
- Severity: Medium
- Confidence: High
- Location: `django/utils/translation/trans_real.py:396`
- Scanner: bandit

```text
395     elif isinstance(message, SafeData):
396         result = mark_safe(result)
397     return result
```

Scanner evidence: Bandit test `B703` (django_mark_safe) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/translation/trans_real.py:396 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B703` (django_mark_safe) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/translation/trans_real.py:396 |
| bandit | risky_sink | Supported | low | Bandit test `B703` (django_mark_safe) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 179. Use of mark_safe() may expose cross-site scripting vulnerabilities and should be reviewed.

- Finding ID: `bf720f83b2e3`
- Category: Bandit B308
- Severity: Medium
- Confidence: High
- Location: `django/utils/translation/trans_real.py:396`
- Scanner: bandit

```text
395     elif isinstance(message, SafeData):
396         result = mark_safe(result)
397     return result
```

Scanner evidence: Bandit test `B308` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/translation/trans_real.py:396 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B308` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/translation/trans_real.py:396 |
| bandit | risky_sink | Supported | low | Bandit test `B308` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 180. 使用了 shell=True 的子进程调用

- Finding ID: `86f3f8bdf68b`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `django/utils/version.py:90`
- Scanner: rule-based-scanner

```text
shell=True,
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/version.py:90 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/version.py:90 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 181. 使用了 shell=True 的子进程调用

- Finding ID: `c115cdda7130`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `scripts/manage_translations.py:84`
- Scanner: rule-based-scanner

```text
shell=True,
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | scripts/manage_translations.py:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | scripts/manage_translations.py:84 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 182. 发现危险动态执行函数

- Finding ID: `162c9849346a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `scripts/manage_translations.py:221`
- Scanner: rule-based-scanner

```text
eval(options.cmd[0])(options.resources, options.languages)
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | scripts/manage_translations.py:221 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | scripts/manage_translations.py:221 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 183. Use of possibly insecure function - consider using safer ast.literal_eval.

- Finding ID: `c0f17e637389`
- Category: Bandit B307
- Severity: Medium
- Confidence: High
- Location: `scripts/manage_translations.py:221`
- Scanner: bandit

```text
220 
221     eval(options.cmd[0])(options.resources, options.languages)
```

Scanner evidence: Bandit test `B307` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:221 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B307` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:221 |
| bandit | risky_sink | Supported | low | Bandit test `B307` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 184. Try, Except, Pass detected.

- Finding ID: `9b83a68cade5`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/apps/config.py:115`
- Scanner: bandit

```text
114             app_module = import_module(entry)
115         except Exception:
116             pass
117         else:
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/apps/config.py:115 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/apps/config.py:115 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 185. Try, Except, Pass detected.

- Finding ID: `c92218bd967b`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/apps/config.py:198`
- Scanner: bandit

```text
197                 app_config_class = import_string(entry)
198             except Exception:
199                 pass
200         # If both import_module and import_string failed, it means that entry
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/apps/config.py:198 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/apps/config.py:198 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 186. Try, Except, Pass detected.

- Finding ID: `13a4d30a2c82`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/contrib/sessions/backends/base.py:109`
- Scanner: bandit

```text
108             logger.warning("Session data corrupted")
109         except Exception:
110             # ValueError, unpickling exceptions. If any of these happen, just
111             # return an empty dictionary (an empty session).
112             pass
113         return {}
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/sessions/backends/base.py:109 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/sessions/backends/base.py:109 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 187. Consider possible security implications associated with pickle module.

- Finding ID: `64de23692f4b`
- Category: Bandit B403
- Severity: Low
- Confidence: High
- Location: `django/core/cache/backends/db.py:3`
- Scanner: bandit

```text
2 import base64
3 import pickle
4 from datetime import datetime
```

Scanner evidence: Bandit test `B403` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:3 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B403` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:3 |
| bandit | risky_sink | Supported | low | Bandit test `B403` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 188. Consider possible security implications associated with pickle module.

- Finding ID: `1108da6f8d45`
- Category: Bandit B403
- Severity: Low
- Confidence: High
- Location: `django/core/cache/backends/filebased.py:5`
- Scanner: bandit

```text
4 import os
5 import pickle
6 import random
```

Scanner evidence: Bandit test `B403` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/filebased.py:5 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B403` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/filebased.py:5 |
| bandit | risky_sink | Supported | low | Bandit test `B403` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 189. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `c41d4ba8d80e`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/core/cache/backends/filebased.py:111`
- Scanner: bandit

```text
110         # Delete a random selection of entries
111         filelist = random.sample(filelist, int(num_entries / self._cull_frequency))
112         for fname in filelist:
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/filebased.py:111 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/filebased.py:111 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 190. Consider possible security implications associated with pickle module.

- Finding ID: `2e185086ab20`
- Category: Bandit B403
- Severity: Low
- Confidence: High
- Location: `django/core/cache/backends/locmem.py:2`
- Scanner: bandit

```text
1 "Thread-safe in-memory cache backend."
2 import pickle
3 import time
```

Scanner evidence: Bandit test `B403` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/locmem.py:2 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B403` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/locmem.py:2 |
| bandit | risky_sink | Supported | low | Bandit test `B403` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 191. Consider possible security implications associated with pickle module.

- Finding ID: `1e4c3a2c7ea3`
- Category: Bandit B403
- Severity: Low
- Confidence: High
- Location: `django/core/cache/backends/memcached.py:3`
- Scanner: bandit

```text
2 
3 import pickle
4 import re
```

Scanner evidence: Bandit test `B403` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/memcached.py:3 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B403` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/memcached.py:3 |
| bandit | risky_sink | Supported | low | Bandit test `B403` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 192. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `7c809199124e`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/core/cache/backends/redis.py:70`
- Scanner: bandit

```text
69             return 0
70         return random.randint(1, len(self._servers) - 1)
71
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/redis.py:70 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/redis.py:70 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 193. Consider possible security implications associated with the subprocess module.

- Finding ID: `e01852295e52`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `django/core/management/commands/dbshell.py:1`
- Scanner: bandit

```text
1 import subprocess
2 
3 from django.core.management.base import BaseCommand, CommandError
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/commands/dbshell.py:1 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/commands/dbshell.py:1 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 194. Consider possible security implications associated with the subprocess module.

- Finding ID: `17253a960bb3`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `django/core/management/utils.py:4`
- Scanner: bandit

```text
3 from pathlib import Path
4 from subprocess import PIPE, run
5
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/utils.py:4 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/utils.py:4 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 195. subprocess call - check for execution of untrusted input.

- Finding ID: `c37d034f221c`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `django/core/management/utils.py:20`
- Scanner: bandit

```text
19     try:
20         p = run(args, stdout=PIPE, stderr=PIPE, close_fds=os.name != "nt")
21     except OSError as err:
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/management/utils.py:20 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/management/utils.py:20 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 196. Consider possible security implications associated with pickle module.

- Finding ID: `15f500b3501c`
- Category: Bandit B403
- Severity: Low
- Confidence: High
- Location: `django/core/serializers/base.py:4`
- Scanner: bandit

```text
3 """
4 import pickle
5 from io import StringIO
```

Scanner evidence: Bandit test `B403` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/serializers/base.py:4 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B403` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/serializers/base.py:4 |
| bandit | risky_sink | Supported | low | Bandit test `B403` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 197. Using pulldom to parse untrusted XML data is known to be vulnerable to XML attacks. Replace pulldom with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called.

- Finding ID: `4b73242db6b5`
- Category: Bandit B409
- Severity: Low
- Confidence: High
- Location: `django/core/serializers/xml_serializer.py:5`
- Scanner: bandit

```text
4 import json
5 from xml.dom import pulldom
6 from xml.sax import handler
```

Scanner evidence: Bandit test `B409` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/serializers/xml_serializer.py:5 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B409` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/serializers/xml_serializer.py:5 |
| bandit | risky_sink | Supported | low | Bandit test `B409` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 198. Using handler to parse untrusted XML data is known to be vulnerable to XML attacks. Replace handler with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called.

- Finding ID: `8aa939442651`
- Category: Bandit B406
- Severity: Low
- Confidence: High
- Location: `django/core/serializers/xml_serializer.py:6`
- Scanner: bandit

```text
5 from xml.dom import pulldom
6 from xml.sax import handler
7 from xml.sax.expatreader import ExpatParser as _ExpatParser
```

Scanner evidence: Bandit test `B406` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/serializers/xml_serializer.py:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B406` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/serializers/xml_serializer.py:6 |
| bandit | risky_sink | Supported | low | Bandit test `B406` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 199. Using ExpatParser to parse untrusted XML data is known to be vulnerable to XML attacks. Replace ExpatParser with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called.

- Finding ID: `7578a5cd0dce`
- Category: Bandit B406
- Severity: Low
- Confidence: High
- Location: `django/core/serializers/xml_serializer.py:7`
- Scanner: bandit

```text
6 from xml.sax import handler
7 from xml.sax.expatreader import ExpatParser as _ExpatParser
8
```

Scanner evidence: Bandit test `B406` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/serializers/xml_serializer.py:7 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B406` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/serializers/xml_serializer.py:7 |
| bandit | risky_sink | Supported | low | Bandit test `B406` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 200. Consider possible security implications associated with the subprocess module.

- Finding ID: `7d770128684d`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `django/db/backends/base/client.py:2`
- Scanner: bandit

```text
1 import os
2 import subprocess
3
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/base/client.py:2 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/base/client.py:2 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 201. subprocess call - check for execution of untrusted input.

- Finding ID: `8ce8dac2a8cc`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `django/db/backends/base/client.py:28`
- Scanner: bandit

```text
27         env = {**os.environ, **env} if env else None
28         subprocess.run(args, env=env, check=True)
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/base/client.py:28 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/base/client.py:28 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 202. Consider possible security implications associated with the subprocess module.

- Finding ID: `602ec48bbd48`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `django/db/backends/mysql/creation.py:2`
- Scanner: bandit

```text
1 import os
2 import subprocess
3 import sys
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/mysql/creation.py:2 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/mysql/creation.py:2 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 203. subprocess call - check for execution of untrusted input.

- Finding ID: `08799036c4ac`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `django/db/backends/mysql/creation.py:77`
- Scanner: bandit

```text
76 
77         with subprocess.Popen(
78             dump_cmd, stdout=subprocess.PIPE, env=dump_env
79         ) as dump_proc:
80             with subprocess.Popen(
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/mysql/creation.py:77 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/mysql/creation.py:77 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 204. subprocess call - check for execution of untrusted input.

- Finding ID: `6b541587dd5d`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `django/db/backends/mysql/creation.py:80`
- Scanner: bandit

```text
79         ) as dump_proc:
80             with subprocess.Popen(
81                 load_cmd,
82                 stdin=dump_proc.stdout,
83                 stdout=subprocess.DEVNULL,
84                 env=load_env,
85             ):
86                 # Allow dump_proc to receive a SIGPIPE if the load process exits.
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/mysql/creation.py:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/mysql/creation.py:80 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 205. Try, Except, Pass detected.

- Finding ID: `6364f69d23eb`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/http/response.py:309`
- Scanner: bandit

```text
308                 closer()
309             except Exception:
310                 pass
311         # Free resources that were still referenced.
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/http/response.py:309 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/http/response.py:309 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 206. Try, Except, Pass detected.

- Finding ID: `7e70f4773f0c`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/http/response.py:384`
- Scanner: bandit

```text
383                     value.close()
384                 except Exception:
385                     pass
386         else:
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/http/response.py:384 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/http/response.py:384 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 207. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `2908ed6ab45a`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/template/defaultfilters.py:628`
- Scanner: bandit

```text
627     """Return a random item from the list."""
628     return random_module.choice(value)
629
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaultfilters.py:628 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaultfilters.py:628 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 208. Consider possible security implications associated with PicklingError module.

- Finding ID: `a0d72e3fbffb`
- Category: Bandit B403
- Severity: Low
- Confidence: High
- Location: `django/urls/resolvers.py:13`
- Scanner: bandit

```text
12 from importlib import import_module
13 from pickle import PicklingError
14 from urllib.parse import quote
```

Scanner evidence: Bandit test `B403` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/urls/resolvers.py:13 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B403` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/urls/resolvers.py:13 |
| bandit | risky_sink | Supported | low | Bandit test `B403` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 209. Consider possible security implications associated with the subprocess module.

- Finding ID: `3709804a673a`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `django/utils/autoreload.py:6`
- Scanner: bandit

```text
5 import signal
6 import subprocess
7 import sys
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/autoreload.py:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/autoreload.py:6 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 210. subprocess call - check for execution of untrusted input.

- Finding ID: `512bf4115f40`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `django/utils/autoreload.py:274`
- Scanner: bandit

```text
273     while True:
274         p = subprocess.run(args, env=new_environ, close_fds=False)
275         if p.returncode != 3:
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/autoreload.py:274 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/autoreload.py:274 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 211. Try, Except, Pass detected.

- Finding ID: `63e9a8d406c3`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/utils/autoreload.py:338`
- Scanner: bandit

```text
337             get_resolver().urlconf_module
338         except Exception:
339             # Loading the urlconf can result in errors during development.
340             # If this occurs then swallow the error and continue.
341             pass
342         logger.debug("Apps ready_event triggered. Sending autoreload_started signal.")
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/autoreload.py:338 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/autoreload.py:338 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 212. Try, Except, Pass detected.

- Finding ID: `fb51ca6e95d6`
- Category: Bandit B110
- Severity: Low
- Confidence: High
- Location: `django/utils/http.py:151`
- Scanner: bandit

```text
150         return parse_http_date(date)
151     except Exception:
152         pass
153
```

Scanner evidence: Bandit test `B110` (try_except_pass) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/http.py:151 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B110` (try_except_pass) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/http.py:151 |
| bandit | risky_sink | Supported | low | Bandit test `B110` (try_except_pass) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 213. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `148db07d5e5d`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/utils/lorem_ipsum.py:235`
- Scanner: multi-scanner

```text
234     sections = [
235         " ".join(random.sample(WORDS, random.randint(3, 12)))
236         for i in range(random.randint(1, 5))
```

Scanner evidence: bandit: Bandit test `B311` (blacklist) reported this issue. | bandit: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | django/utils/lorem_ipsum.py:235 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | bandit: Bandit test `B311` (blacklist) reported this issue. \| bandit: Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | django/utils/lorem_ipsum.py:235 |
| multi-scanner | risky_sink | Supported | low | bandit: Bandit test `B311` (blacklist) reported this issue. \| bandit: Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 214. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `110cd203d64c`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/utils/lorem_ipsum.py:236`
- Scanner: bandit

```text
235         " ".join(random.sample(WORDS, random.randint(3, 12)))
236         for i in range(random.randint(1, 5))
237     ]
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/lorem_ipsum.py:236 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/lorem_ipsum.py:236 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 215. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `4e77bf8df9b9`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/utils/lorem_ipsum.py:240`
- Scanner: bandit

```text
239     # Convert to sentence case and add end punctuation.
240     return "%s%s%s" % (s[0].upper(), s[1:], random.choice("?."))
241
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/lorem_ipsum.py:240 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/lorem_ipsum.py:240 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 216. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `8e79de6014d9`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/utils/lorem_ipsum.py:249`
- Scanner: bandit

```text
248     """
249     return " ".join(sentence() for i in range(random.randint(1, 4)))
250
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/lorem_ipsum.py:249 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/lorem_ipsum.py:249 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 217. Standard pseudo-random generators are not suitable for security/cryptographic purposes.

- Finding ID: `ad236d63cdb3`
- Category: Bandit B311
- Severity: Low
- Confidence: High
- Location: `django/utils/lorem_ipsum.py:283`
- Scanner: bandit

```text
282             count -= c
283             word_list += random.sample(WORDS, c)
284     else:
```

Scanner evidence: Bandit test `B311` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/lorem_ipsum.py:283 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B311` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/lorem_ipsum.py:283 |
| bandit | risky_sink | Supported | low | Bandit test `B311` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 218. Consider possible security implications associated with the subprocess module.

- Finding ID: `f460d3986e52`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `django/utils/version.py:4`
- Scanner: bandit

```text
3 import os
4 import subprocess
5 import sys
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/version.py:4 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/version.py:4 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 219. Starting a process with a partial executable path

- Finding ID: `595e8621a562`
- Category: Bandit B607
- Severity: Low
- Confidence: High
- Location: `django/utils/version.py:86`
- Scanner: bandit

```text
85     repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
86     git_log = subprocess.run(
87         "git log --pretty=format:%ct --quiet -1 HEAD",
88         stdout=subprocess.PIPE,
89         stderr=subprocess.PIPE,
90         shell=True,
91         cwd=repo_dir,
92         universal_newlines=True,
93     )
94     timestamp = git_log.stdout
```

Scanner evidence: Bandit test `B607` (start_process_with_partial_path) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/version.py:86 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B607` (start_process_with_partial_path) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/version.py:86 |
| bandit | risky_sink | Supported | low | Bandit test `B607` (start_process_with_partial_path) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 220. subprocess call with shell=True seems safe, but may be changed in the future, consider rewriting without shell

- Finding ID: `277350cc7b10`
- Category: Bandit B602
- Severity: Low
- Confidence: High
- Location: `django/utils/version.py:90`
- Scanner: bandit

```text
89         stderr=subprocess.PIPE,
90         shell=True,
91         cwd=repo_dir,
92         universal_newlines=True,
93     )
94     timestamp = git_log.stdout
95     tz = datetime.timezone.utc
96     try:
97         timestamp = datetime.datetime.fromtimestamp(int(timestamp), tz=tz)
98     except ValueError:
```

Scanner evidence: Bandit test `B602` (subprocess_popen_with_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/version.py:90 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B602` (subprocess_popen_with_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/version.py:90 |
| bandit | risky_sink | Supported | low | Bandit test `B602` (subprocess_popen_with_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 221. Using XMLGenerator to parse untrusted XML data is known to be vulnerable to XML attacks. Replace XMLGenerator with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called.

- Finding ID: `e273fa3d0f63`
- Category: Bandit B406
- Severity: Low
- Confidence: High
- Location: `django/utils/xmlutils.py:6`
- Scanner: bandit

```text
5 import re
6 from xml.sax.saxutils import XMLGenerator
7
```

Scanner evidence: Bandit test `B406` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/utils/xmlutils.py:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B406` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/utils/xmlutils.py:6 |
| bandit | risky_sink | Supported | low | Bandit test `B406` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 222. Consider possible security implications associated with the subprocess module.

- Finding ID: `564b6a64a534`
- Category: Bandit B404
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:23`
- Scanner: bandit

```text
22 from argparse import ArgumentParser
23 from subprocess import PIPE, run
24
```

Scanner evidence: Bandit test `B404` (blacklist) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B404` (blacklist) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:23 |
| bandit | risky_sink | Supported | low | Bandit test `B404` (blacklist) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 223. Starting a process with a partial executable path

- Finding ID: `1e7224056dd9`
- Category: Bandit B607
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:132`
- Scanner: bandit

```text
131             )
132             p = run(
133                 ["msgfmt", "-vc", "-o", "/dev/null", po_path],
134                 stdout=PIPE,
135                 stderr=PIPE,
136                 env={"LANG": "C"},
137                 encoding="utf-8",
138             )
139             if p.returncode == 0:
```

Scanner evidence: Bandit test `B607` (start_process_with_partial_path) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:132 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B607` (start_process_with_partial_path) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:132 |
| bandit | risky_sink | Supported | low | Bandit test `B607` (start_process_with_partial_path) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 224. subprocess call - check for execution of untrusted input.

- Finding ID: `97ee82796f8e`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:132`
- Scanner: bandit

```text
131             )
132             p = run(
133                 ["msgfmt", "-vc", "-o", "/dev/null", po_path],
134                 stdout=PIPE,
135                 stderr=PIPE,
136                 env={"LANG": "C"},
137                 encoding="utf-8",
138             )
139             if p.returncode == 0:
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:132 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:132 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 225. Starting a process with a partial executable path

- Finding ID: `89cddfa631d5`
- Category: Bandit B607
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:159`
- Scanner: bandit

```text
158         if languages is None:
159             run(
160                 [
161                     "tx",
162                     "pull",
163                     "-r",
164                     _tx_resource_for_name(name),
165                     "-a",
166                     "-f",
167                     "--minimum-perc=5",
168                 ]
169             )
170             target_langs = sorted(
```

Scanner evidence: Bandit test `B607` (start_process_with_partial_path) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:159 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B607` (start_process_with_partial_path) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:159 |
| bandit | risky_sink | Supported | low | Bandit test `B607` (start_process_with_partial_path) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 226. subprocess call - check for execution of untrusted input.

- Finding ID: `94cdecdb0430`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:159`
- Scanner: bandit

```text
158         if languages is None:
159             run(
160                 [
161                     "tx",
162                     "pull",
163                     "-r",
164                     _tx_resource_for_name(name),
165                     "-a",
166                     "-f",
167                     "--minimum-perc=5",
168                 ]
169             )
170             target_langs = sorted(
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:159 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:159 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 227. Starting a process with a partial executable path

- Finding ID: `551eecaf9a4c`
- Category: Bandit B607
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:175`
- Scanner: bandit

```text
174             for lang in languages:
175                 run(["tx", "pull", "-r", _tx_resource_for_name(name), "-f", "-l", lang])
176             target_langs = languages
```

Scanner evidence: Bandit test `B607` (start_process_with_partial_path) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:175 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B607` (start_process_with_partial_path) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:175 |
| bandit | risky_sink | Supported | low | Bandit test `B607` (start_process_with_partial_path) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 228. subprocess call - check for execution of untrusted input.

- Finding ID: `3595f5ab7231`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:175`
- Scanner: bandit

```text
174             for lang in languages:
175                 run(["tx", "pull", "-r", _tx_resource_for_name(name), "-f", "-l", lang])
176             target_langs = languages
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:175 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:175 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 229. Starting a process with a partial executable path

- Finding ID: `47b33349a312`
- Category: Bandit B607
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:191`
- Scanner: bandit

```text
190                 continue
191             run(["msgcat", "--no-location", "-o", po_path, po_path])
192             msgfmt = run(["msgfmt", "-c", "-o", "%s.mo" % po_path[:-3], po_path])
```

Scanner evidence: Bandit test `B607` (start_process_with_partial_path) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:191 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B607` (start_process_with_partial_path) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:191 |
| bandit | risky_sink | Supported | low | Bandit test `B607` (start_process_with_partial_path) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 230. subprocess call - check for execution of untrusted input.

- Finding ID: `af2121050446`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:191`
- Scanner: bandit

```text
190                 continue
191             run(["msgcat", "--no-location", "-o", po_path, po_path])
192             msgfmt = run(["msgfmt", "-c", "-o", "%s.mo" % po_path[:-3], po_path])
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:191 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:191 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 231. Starting a process with a partial executable path

- Finding ID: `a18ec459aaed`
- Category: Bandit B607
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:192`
- Scanner: bandit

```text
191             run(["msgcat", "--no-location", "-o", po_path, po_path])
192             msgfmt = run(["msgfmt", "-c", "-o", "%s.mo" % po_path[:-3], po_path])
193             if msgfmt.returncode != 0:
```

Scanner evidence: Bandit test `B607` (start_process_with_partial_path) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:192 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B607` (start_process_with_partial_path) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:192 |
| bandit | risky_sink | Supported | low | Bandit test `B607` (start_process_with_partial_path) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 232. subprocess call - check for execution of untrusted input.

- Finding ID: `78cd22b27412`
- Category: Bandit B603
- Severity: Low
- Confidence: High
- Location: `scripts/manage_translations.py:192`
- Scanner: bandit

```text
191             run(["msgcat", "--no-location", "-o", po_path, po_path])
192             msgfmt = run(["msgfmt", "-c", "-o", "%s.mo" % po_path[:-3], po_path])
193             if msgfmt.returncode != 0:
```

Scanner evidence: Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | scripts/manage_translations.py:192 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | scripts/manage_translations.py:192 |
| bandit | risky_sink | Supported | low | Bandit test `B603` (subprocess_without_shell_equals_true) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 233. Possible SQL injection vector through string-based query construction.

- Finding ID: `5f486f1578d2`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:70`
- Scanner: bandit

```text
69             cursor.execute(
70                 "SELECT %s, %s, %s FROM %s WHERE %s IN (%s)"
71                 % (
72                     quote_name("cache_key"),
73                     quote_name("value"),
74                     quote_name("expires"),
75                     table,
76                     quote_name("cache_key"),
77                     ", ".join(["%s"] * len(key_map)),
78                 ),
79                 list(key_map),
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:70 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:70 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 234. Possible SQL injection vector through string-based query construction.

- Finding ID: `ab0c7a65a7a5`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:121`
- Scanner: bandit

```text
120         with connection.cursor() as cursor:
121             cursor.execute("SELECT COUNT(*) FROM %s" % table)
122             num = cursor.fetchone()[0]
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:121 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:121 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 235. Possible SQL injection vector through string-based query construction.

- Finding ID: `62d61f389f93`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:144`
- Scanner: bandit

```text
143                     cursor.execute(
144                         "SELECT %s, %s FROM %s WHERE %s = %%s"
145                         % (
146                             quote_name("cache_key"),
147                             quote_name("expires"),
148                             table,
149                             quote_name("cache_key"),
150                         ),
151                         [key],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:144 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 236. Possible SQL injection vector through string-based query construction.

- Finding ID: `f973a1285a68`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:170`
- Scanner: bandit

```text
169                         cursor.execute(
170                             "UPDATE %s SET %s = %%s WHERE %s = %%s"
171                             % (table, quote_name("expires"), quote_name("cache_key")),
172                             [exp, key],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:170 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:170 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 237. Possible SQL injection vector through string-based query construction.

- Finding ID: `ae6cbeab4ae3`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:178`
- Scanner: bandit

```text
177                         cursor.execute(
178                             "UPDATE %s SET %s = %%s, %s = %%s WHERE %s = %%s"
179                             % (
180                                 table,
181                                 quote_name("value"),
182                                 quote_name("expires"),
183                                 quote_name("cache_key"),
184                             ),
185                             [b64encoded, exp, key],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:178 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:178 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 238. Possible SQL injection vector through string-based query construction.

- Finding ID: `7b876f6f1e3d`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:189`
- Scanner: bandit

```text
188                         cursor.execute(
189                             "INSERT INTO %s (%s, %s, %s) VALUES (%%s, %%s, %%s)"
190                             % (
191                                 table,
192                                 quote_name("cache_key"),
193                                 quote_name("value"),
194                                 quote_name("expires"),
195                             ),
196                             [key, b64encoded, exp],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:189 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:189 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 239. Possible SQL injection vector through string-based query construction.

- Finding ID: `79bcbd88804d`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:225`
- Scanner: bandit

```text
224             cursor.execute(
225                 "DELETE FROM %s WHERE %s IN (%s)"
226                 % (
227                     table,
228                     quote_name("cache_key"),
229                     ", ".join(["%s"] * len(keys)),
230                 ),
231                 keys,
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:225 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:225 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 240. Possible SQL injection vector through string-based query construction.

- Finding ID: `38efa575036a`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:246`
- Scanner: bandit

```text
245             cursor.execute(
246                 "SELECT %s FROM %s WHERE %s = %%s and expires > %%s"
247                 % (
248                     quote_name("cache_key"),
249                     quote_name(self._table),
250                     quote_name("cache_key"),
251                 ),
252                 [key, connection.ops.adapt_datetimefield_value(now)],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:246 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:246 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 241. Possible SQL injection vector through string-based query construction.

- Finding ID: `8f59d3664bf6`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:263`
- Scanner: bandit

```text
262             cursor.execute(
263                 "DELETE FROM %s WHERE expires < %%s" % table,
264                 [connection.ops.adapt_datetimefield_value(now)],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:263 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:263 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 242. Possible SQL injection vector through string-based query construction.

- Finding ID: `8c819debdf12`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:276`
- Scanner: bandit

```text
275                     cursor.execute(
276                         "DELETE FROM %s WHERE cache_key < %%s" % table,
277                         [last_cache_key[0]],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:276 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:276 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 243. Possible SQL injection vector through string-based query construction.

- Finding ID: `7c3e3d2a405e`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/db.py:285`
- Scanner: bandit

```text
284         with connection.cursor() as cursor:
285             cursor.execute("DELETE FROM %s" % table)
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/cache/backends/db.py:285 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/cache/backends/db.py:285 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 244. 安全场景使用不安全随机数生成器

- Finding ID: `988ce79428a0`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/redis.py:70`
- Scanner: rule-based-scanner

```text
return random.randint(1, len(self._servers) - 1)
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/redis.py:70 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/redis.py:70 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 245. Possible SQL injection vector through string-based query construction.

- Finding ID: `c4dff30d6cc0`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/mysql/base.py:334`
- Scanner: bandit

```text
333                     cursor.execute(
334                         """
335                         SELECT REFERRING.`%s`, REFERRING.`%s` FROM `%s` as REFERRING
336                         LEFT JOIN `%s` as REFERRED
337                         ON (REFERRING.`%s` = REFERRED.`%s`)
338                         WHERE REFERRING.`%s` IS NOT NULL AND REFERRED.`%s` IS NULL
339                         """
340                         % (
341                             primary_key_column_name,
342                             column_name,
343                             table_name,
344                             referenced_table_name,
345                             column_name,
346                             referenced_column_name,
347                             column_name,
348                             referenced_column_name,
349                         )
350                     )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/mysql/base.py:334 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/mysql/base.py:334 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 246. Possible SQL injection vector through string-based query construction.

- Finding ID: `368a79861f31`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/mysql/introspection.py:140`
- Scanner: bandit

```text
139         cursor.execute(
140             "SELECT * FROM %s LIMIT 1" % self.connection.ops.quote_name(table_name)
141         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/mysql/introspection.py:140 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/mysql/introspection.py:140 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 247. Possible SQL injection vector through string-based query construction.

- Finding ID: `1ad547a65fd6`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/mysql/schema.py:112`
- Scanner: bandit

```text
111             self.execute(
112                 "UPDATE %(table)s SET %(column)s = %%s"
113                 % {
114                     "table": self.quote_name(model._meta.db_table),
115                     "column": self.quote_name(field.column),
116                 },
117                 [effective_default],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/mysql/schema.py:112 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/mysql/schema.py:112 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 248. Possible SQL injection vector through string-based query construction.

- Finding ID: `19590b65a3b0`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/oracle/base.py:283`
- Scanner: bandit

```text
282                 cursor.execute(
283                     "SELECT 1 FROM DUAL WHERE DUMMY %s"
284                     % self._standard_operators["contains"],
285                     ["X"],
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/base.py:283 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/base.py:283 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 249. Possible SQL injection vector through string-based query construction.

- Finding ID: `329b80e589bd`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/oracle/introspection.py:161`
- Scanner: bandit

```text
160         cursor.execute(
161             "SELECT * FROM {} WHERE ROWNUM < 2 AND {} > 0".format(
162                 self.connection.ops.quote_name(table_name), self.cache_bust_counter
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/introspection.py:161 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/introspection.py:161 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 250. Possible SQL injection vector through string-based query construction.

- Finding ID: `feef25efd8e3`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/oracle/schema.py:54`
- Scanner: bandit

```text
53         self.execute(
54             """
55             DECLARE
56                 i INTEGER;
57             BEGIN
58                 SELECT COUNT(1) INTO i FROM USER_SEQUENCES
59                     WHERE SEQUENCE_NAME = '%(sq_name)s';
60                 IF i = 1 THEN
61                     EXECUTE IMMEDIATE 'DROP SEQUENCE "%(sq_name)s"';
62                 END IF;
63             END;
64         /"""
65             % {
66                 "sq_name": self.connection.ops._get_no_autofield_sequence_name(
67                     model._meta.db_table
68                 )
69             }
70         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/schema.py:54 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/schema.py:54 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 251. Possible SQL injection vector through string-based query construction.

- Finding ID: `9ac92868626b`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/oracle/schema.py:136`
- Scanner: bandit

```text
135         self.execute(
136             "UPDATE %s set %s=%s"
137             % (
138                 self.quote_name(model._meta.db_table),
139                 self.quote_name(new_temp_field.column),
140                 new_value,
141             )
142         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/schema.py:136 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/schema.py:136 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 252. Possible SQL injection vector through string-based query construction.

- Finding ID: `a7fa2f1157f3`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/postgresql/introspection.py:103`
- Scanner: bandit

```text
102         cursor.execute(
103             "SELECT * FROM %s LIMIT 1" % self.connection.ops.quote_name(table_name)
104         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/postgresql/introspection.py:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/postgresql/introspection.py:103 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 253. 安全场景使用不安全随机数生成器

- Finding ID: `09c62284211c`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/base.py:284`
- Scanner: rule-based-scanner

```text
conn.create_function("RAND", 0, random.random)
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/sqlite3/base.py:284 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/sqlite3/base.py:284 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 254. Possible SQL injection vector through string-based query construction.

- Finding ID: `0ef55dcd9edf`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/base.py:375`
- Scanner: bandit

```text
374                     primary_key_value, bad_value = cursor.execute(
375                         "SELECT %s, %s FROM %s WHERE rowid = %%s"
376                         % (
377                             self.ops.quote_name(primary_key_column_name),
378                             self.ops.quote_name(column_name),
379                             self.ops.quote_name(table_name),
380                         ),
381                         (rowid,),
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/base.py:375 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/base.py:375 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 255. Possible SQL injection vector through string-based query construction.

- Finding ID: `2eebe07301b6`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/base.py:414`
- Scanner: bandit

```text
413                         cursor.execute(
414                             """
415                             SELECT REFERRING.`%s`, REFERRING.`%s` FROM `%s` as REFERRING
416                             LEFT JOIN `%s` as REFERRED
417                             ON (REFERRING.`%s` = REFERRED.`%s`)
418                             WHERE REFERRING.`%s` IS NOT NULL AND REFERRED.`%s` IS NULL
419                             """
420                             % (
421                                 primary_key_column_name,
422                                 column_name,
423                                 table_name,
424                                 referenced_table_name,
425                                 column_name,
426                                 referenced_column_name,
427                                 column_name,
428                                 referenced_column_name,
429                             )
430                         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/base.py:414 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/base.py:414 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 256. Possible SQL injection vector through string-based query construction.

- Finding ID: `6620009dddbb`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/introspection.py:420`
- Scanner: bandit

```text
419             table_schema = cursor.execute(
420                 "SELECT sql FROM sqlite_master WHERE type='table' and name=%s"
421                 % (self.connection.ops.quote_name(table_name),)
422             ).fetchone()[0]
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/introspection.py:420 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/introspection.py:420 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 257. Possible SQL injection vector through string-based query construction.

- Finding ID: `986e78cdcc89`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/introspection.py:441`
- Scanner: bandit

```text
440             cursor.execute(
441                 "SELECT sql FROM sqlite_master "
442                 "WHERE type='index' AND name=%s" % self.connection.ops.quote_name(index)
443             )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/introspection.py:441 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/introspection.py:441 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 258. Possible SQL injection vector through string-based query construction.

- Finding ID: `93fb209a40bd`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/schema.py:327`
- Scanner: bandit

```text
326         self.execute(
327             "INSERT INTO %s (%s) SELECT %s FROM %s"
328             % (
329                 self.quote_name(new_model._meta.db_table),
330                 ", ".join(self.quote_name(x) for x in mapping),
331                 ", ".join(mapping.values()),
332                 self.quote_name(model._meta.db_table),
333             )
334         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/schema.py:327 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/schema.py:327 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 259. Possible SQL injection vector through string-based query construction.

- Finding ID: `da7b04ac4adb`
- Category: Bandit B608
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/schema.py:485`
- Scanner: bandit

```text
484         self.execute(
485             "INSERT INTO %s (%s) SELECT %s FROM %s"
486             % (
487                 self.quote_name(new_field.remote_field.through._meta.db_table),
488                 ", ".join(
489                     [
490                         "id",
491                         new_field.m2m_column_name(),
492                         new_field.m2m_reverse_name(),
493                     ]
494                 ),
495                 ", ".join(
496                     [
497                         "id",
498                         old_field.m2m_column_name(),
499                         old_field.m2m_reverse_name(),
500                     ]
501                 ),
502                 self.quote_name(old_field.remote_field.through._meta.db_table),
503             )
504         )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/schema.py:485 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/schema.py:485 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 260. Use of extra potential SQL attack vector.

- Finding ID: `1082d2c5413b`
- Category: Bandit B610
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/fields/related_descriptors.py:1021`
- Scanner: bandit

```text
1020             qn = connection.ops.quote_name
1021             queryset = queryset.extra(
1022                 select={
1023                     "_prefetch_related_val_%s"
1024                     % f.attname: "%s.%s"
1025                     % (qn(join_table), qn(f.column))
1026                     for f in fk.local_related_fields
1027                 }
1028             )
1029             return (
```

Scanner evidence: Bandit test `B610` (django_extra_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/fields/related_descriptors.py:1021 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B610` (django_extra_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/fields/related_descriptors.py:1021 |
| bandit | risky_sink | Supported | low | Bandit test `B610` (django_extra_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 261. Use of RawSQL potential SQL attack vector.

- Finding ID: `38644e17e0a8`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:243`
- Scanner: bandit

```text
242             annotations[alias] = select_idx
243             select.append((RawSQL(sql, params), alias))
244             select_idx += 1
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:243 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:243 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 262. Use of RawSQL potential SQL attack vector.

- Finding ID: `e66aca3758e7`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:366`
- Scanner: bandit

```text
365                     OrderBy(
366                         RawSQL(
367                             "%s.%s" % (self.quote_name_unless_alias(table), col), []
368                         ),
369                         descending=descending,
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:366 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:366 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 263. Use of RawSQL potential SQL attack vector.

- Finding ID: `29dee664d66a`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:379`
- Scanner: bandit

```text
378                         OrderBy(
379                             Ref(col, RawSQL(*self.query.extra[col])),
380                             descending=descending,
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:379 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:379 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 264. Use of RawSQL potential SQL attack vector.

- Finding ID: `45047c61719c`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:386`
- Scanner: bandit

```text
385                     yield (
386                         OrderBy(RawSQL(*self.query.extra[col]), descending=descending),
387                         False,
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:386 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:386 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 265. Use of RawSQL potential SQL attack vector.

- Finding ID: `d3d152c43eba`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:431`
- Scanner: bandit

```text
430                     if src == sel_expr:
431                         resolved.set_source_expressions([RawSQL("%d" % (idx + 1), ())])
432                         break
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:431 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:431 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 266. Use of RawSQL potential SQL attack vector.

- Finding ID: `2d93574c8951`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:445`
- Scanner: bandit

```text
444                     self.query.add_select_col(resolved, col_name)
445                     resolved.set_source_expressions([RawSQL(f"{order_by_idx}", ())])
446             sql, params = self.compile(resolved)
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:445 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:445 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 267. Use of RawSQL potential SQL attack vector.

- Finding ID: `bd11c11250ca`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:1404`
- Scanner: bandit

```text
1403             rhs = "%s.%s" % (qn(alias), qn2(columns[index]))
1404             self.query.where.add(RawSQL("%s = %s" % (lhs_sql, rhs), lhs_params), "AND")
1405
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:1404 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:1404 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 268. Use of RawSQL potential SQL attack vector.

- Finding ID: `bcce9f4e26e1`
- Category: Bandit B611
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/sql/compiler.py:1705`
- Scanner: bandit

```text
1704             sql, params = innerq.get_compiler(connection=self.connection).as_sql()
1705             innerq = RawSQL("SELECT * FROM (%s) subquery" % sql, params)
1706         outerq.add_filter("pk__in", innerq)
```

Scanner evidence: Bandit test `B611` (django_rawsql_used) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:1705 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B611` (django_rawsql_used) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:1705 |
| bandit | risky_sink | Supported | low | Bandit test `B611` (django_rawsql_used) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 269. 安全场景使用不安全随机数生成器

- Finding ID: `9791fa080d47`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/lorem_ipsum.py:235`
- Scanner: rule-based-scanner

```text
" ".join(random.sample(WORDS, random.randint(3, 12)))
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/lorem_ipsum.py:235 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/lorem_ipsum.py:235 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 270. 安全场景使用不安全随机数生成器

- Finding ID: `5a5af5dfdd71`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/lorem_ipsum.py:236`
- Scanner: rule-based-scanner

```text
for i in range(random.randint(1, 5))
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/lorem_ipsum.py:236 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/lorem_ipsum.py:236 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 271. 安全场景使用不安全随机数生成器

- Finding ID: `b8ff79fa97bd`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/lorem_ipsum.py:249`
- Scanner: rule-based-scanner

```text
return " ".join(sentence() for i in range(random.randint(1, 4)))
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/lorem_ipsum.py:249 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/lorem_ipsum.py:249 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 272. Debug 模式或宽松 CORS 配置

- Finding ID: `2cafcac20419`
- Category: Dangerous Configuration
- Severity: Medium
- Confidence: Medium
- Location: `django/views/csrf.py:148`
- Scanner: rule-based-scanner

```text
"more": _("More information is available with DEBUG=True."),
```

Scanner evidence: 规则 `dangerous-config-debug` 命中了高风险代码模式。

Recommendation: 生产环境关闭 Debug，限制 CORS 为具体域名，禁止 Allow-Origin: *。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 配置项影响安全行为; 影响生产环境安全; 验证危险配置的影响

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/views/csrf.py:148 |
| 配置项影响安全行为 | Unknown | - | - |
| 配置值不安全（如 Debug=True、CORS=*） | Supported | rule-based-scanner | 规则 `dangerous-config-debug` 命中了高风险代码模式。 |
| 影响生产环境安全 | Unknown | - | - |
| 验证危险配置的影响 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/views/csrf.py:148 |
| rule-based-scanner | insecure_value | Supported | low | 规则 `dangerous-config-debug` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 273. Debug 模式或宽松 CORS 配置

- Finding ID: `24564feed24a`
- Category: Dangerous Configuration
- Severity: Medium
- Confidence: Medium
- Location: `django/views/debug.py:25`
- Scanner: rule-based-scanner

```text
debug=True,
```

Scanner evidence: 规则 `dangerous-config-debug` 命中了高风险代码模式。

Recommendation: 生产环境关闭 Debug，限制 CORS 为具体域名，禁止 Allow-Origin: *。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 配置项影响安全行为; 影响生产环境安全; 验证危险配置的影响

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/views/debug.py:25 |
| 配置项影响安全行为 | Unknown | - | - |
| 配置值不安全（如 Debug=True、CORS=*） | Supported | rule-based-scanner | 规则 `dangerous-config-debug` 命中了高风险代码模式。 |
| 影响生产环境安全 | Unknown | - | - |
| 验证危险配置的影响 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/views/debug.py:25 |
| rule-based-scanner | insecure_value | Supported | low | 规则 `dangerous-config-debug` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 274. Possible hardcoded password: ''

- Finding ID: `8920520977c8`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/conf/global_settings.py:212`
- Scanner: bandit

```text
211 EMAIL_HOST_USER = ""
212 EMAIL_HOST_PASSWORD = ""
213 EMAIL_USE_TLS = False
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/conf/global_settings.py:212 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/conf/global_settings.py:212 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 275. Possible hardcoded password: ''

- Finding ID: `71bffcd5faac`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/conf/global_settings.py:273`
- Scanner: bandit

```text
272 # loudly.
273 SECRET_KEY = ""
274
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/conf/global_settings.py:273 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/conf/global_settings.py:273 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 276. Possible hardcoded password: '!'

- Finding ID: `da80022ae280`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/contrib/auth/hashers.py:22`
- Scanner: bandit

```text
21 
22 UNUSABLE_PASSWORD_PREFIX = "!"  # This will never be a valid encoded hash
23 UNUSABLE_PASSWORD_SUFFIX_LENGTH = (
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/hashers.py:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/hashers.py:22 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 277. 使用弱加密算法或不安全哈希

- Finding ID: `5d1b619a0eb8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/contrib/auth/hashers.py:634`
- Scanner: rule-based-scanner

```text
hash = hashlib.sha1((salt + password).encode()).hexdigest()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/auth/hashers.py:634 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/auth/hashers.py:634 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 278. 使用弱加密算法或不安全哈希

- Finding ID: `7e85679ebaf8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/contrib/auth/hashers.py:676`
- Scanner: rule-based-scanner

```text
hash = hashlib.md5((salt + password).encode()).hexdigest()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/auth/hashers.py:676 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/auth/hashers.py:676 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 279. 使用弱加密算法或不安全哈希

- Finding ID: `c30db6d63ff7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/contrib/auth/hashers.py:727`
- Scanner: rule-based-scanner

```text
hash = hashlib.sha1(password.encode()).hexdigest()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/auth/hashers.py:727 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/auth/hashers.py:727 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 280. 使用弱加密算法或不安全哈希

- Finding ID: `5bc7dbe3a177`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/contrib/auth/hashers.py:773`
- Scanner: rule-based-scanner

```text
return hashlib.md5(password.encode()).hexdigest()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/auth/hashers.py:773 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/auth/hashers.py:773 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：preferred(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：encoded(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 281. Possible hardcoded password: 'password'

- Finding ID: `635f828bb7dd`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/contrib/auth/management/commands/createsuperuser.py:21`
- Scanner: bandit

```text
20 
21 PASSWORD_FIELD = "password"
22
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/management/commands/createsuperuser.py:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/management/commands/createsuperuser.py:21 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 282. Possible hardcoded password: '_password_reset_token'

- Finding ID: `907dc2a1231d`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/contrib/auth/views.py:249`
- Scanner: bandit

```text
248 
249 INTERNAL_RESET_SESSION_TOKEN = "_password_reset_token"
250
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/views.py:249 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/views.py:249 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 283. Possible hardcoded password: 'set-password'

- Finding ID: `66306af88636`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/contrib/auth/views.py:261`
- Scanner: bandit

```text
260     post_reset_login_backend = None
261     reset_url_token = "set-password"
262     success_url = reverse_lazy("password_reset_complete")
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/auth/views.py:261 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/auth/views.py:261 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 284. Possible SQL injection vector through string-based query construction.

- Finding ID: `07fa42273a32`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/contrib/gis/db/backends/postgis/operations.py:200`
- Scanner: bandit

```text
199                 raise ImproperlyConfigured(
200                     'Cannot determine PostGIS version for database "%s" '
201                     'using command "SELECT postgis_lib_version()". '
202                     "GeoDjango requires at least PostGIS version 2.4. "
203                     "Was the database created from a spatial database "
204                     "template?" % self.connection.settings_dict["NAME"]
205                 )
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/contrib/gis/db/backends/postgis/operations.py:200 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/contrib/gis/db/backends/postgis/operations.py:200 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 285. 使用弱加密算法或不安全哈希

- Finding ID: `c97f18cacf0d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/contrib/staticfiles/storage.py:92`
- Scanner: rule-based-scanner

```text
md5 = hashlib.md5()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/contrib/staticfiles/storage.py:92 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/contrib/staticfiles/storage.py:92 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 286. 使用弱加密算法或不安全哈希

- Finding ID: `061e21ef1e25`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/backends/filebased.py:132`
- Scanner: rule-based-scanner

```text
"".join([hashlib.md5(key.encode()).hexdigest(), self.cache_suffix]),
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/backends/filebased.py:132 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/backends/filebased.py:132 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 287. 使用弱加密算法或不安全哈希

- Finding ID: `a31690d3124b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/core/cache/utils.py:7`
- Scanner: rule-based-scanner

```text
hasher = hashlib.md5()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/core/cache/utils.py:7 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/core/cache/utils.py:7 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 288. Possible hardcoded password: 'django-insecure-'

- Finding ID: `17c0403fad72`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/core/checks/security/base.py:22`
- Scanner: bandit

```text
21 
22 SECRET_KEY_INSECURE_PREFIX = "django-insecure-"
23 SECRET_KEY_MIN_LENGTH = 50
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/core/checks/security/base.py:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/core/checks/security/base.py:22 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 289. Possible hardcoded password: 'ALTER USER %(user)s IDENTIFIED BY "%(password)s"'

- Finding ID: `b1ad3e41374b`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/db/backends/oracle/creation.py:286`
- Scanner: bandit

```text
285         if not success and self._test_settings_get("PASSWORD") is None:
286             set_password = 'ALTER USER %(user)s IDENTIFIED BY "%(password)s"'
287             self._execute_statements(cursor, [set_password], parameters, verbosity)
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/creation.py:286 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/creation.py:286 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 290. Possible SQL injection vector through string-based query construction.

- Finding ID: `17a32abcc08e`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/backends/oracle/operations.py:672`
- Scanner: bandit

```text
671                 select.append(placeholder)
672             query.append("SELECT %s FROM DUAL" % ", ".join(select))
673         # Bulk insert to tables with Oracle identity columns causes Oracle to
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/operations.py:672 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/operations.py:672 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 291. Possible SQL injection vector through string-based query construction.

- Finding ID: `2bd02295cca1`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/backends/oracle/operations.py:676`
- Scanner: bandit

```text
675         # UNION operator. To prevent incorrect SQL, move UNION to a subquery.
676         return "SELECT * FROM (%s)" % " UNION ALL ".join(query)
677
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/oracle/operations.py:676 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/oracle/operations.py:676 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 292. 使用弱加密算法或不安全哈希

- Finding ID: `cc0c62efafcb`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/base.py:252`
- Scanner: rule-based-scanner

```text
"MD5", 1, none_guard(lambda x: hashlib.md5(x.encode()).hexdigest())
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/sqlite3/base.py:252 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/sqlite3/base.py:252 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 293. 使用弱加密算法或不安全哈希

- Finding ID: `dce479623698`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/sqlite3/base.py:262`
- Scanner: rule-based-scanner

```text
"SHA1", 1, none_guard(lambda x: hashlib.sha1(x.encode()).hexdigest())
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/sqlite3/base.py:262 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/sqlite3/base.py:262 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 294. Possible hardcoded password: 'COLLATE'

- Finding ID: `f402e3395968`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/db/backends/sqlite3/introspection.py:522`
- Scanner: bandit

```text
521             for index, token in enumerate(tokens):
522                 if token == "COLLATE":
523                     collation = tokens[index + 1]
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/backends/sqlite3/introspection.py:522 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/backends/sqlite3/introspection.py:522 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 295. 使用弱加密算法或不安全哈希

- Finding ID: `163544a0e4b2`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/db/backends/utils.py:259`
- Scanner: rule-based-scanner

```text
h = hashlib.md5()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/backends/utils.py:259 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/backends/utils.py:259 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 296. 使用弱加密算法或不安全哈希

- Finding ID: `f0ac37cc8465`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/functions/text.py:194`
- Scanner: rule-based-scanner

```text
class MD5(OracleHashMixin, Transform):
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/models/functions/text.py:194 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/models/functions/text.py:194 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 297. 使用弱加密算法或不安全哈希

- Finding ID: `b98f393d0894`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/db/models/functions/text.py:276`
- Scanner: rule-based-scanner

```text
class SHA1(OracleHashMixin, PostgreSQLSHAMixin, Transform):
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/db/models/functions/text.py:276 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/db/models/functions/text.py:276 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 298. Possible SQL injection vector through string-based query construction.

- Finding ID: `b6d1274f922a`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/models/sql/compiler.py:536`
- Scanner: bandit

```text
535                     if not features.supports_parentheses_in_compound:
536                         part_sql = "SELECT * FROM ({})".format(part_sql)
537                     # Add parentheses when combining with compound query if not
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:536 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:536 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 299. Possible SQL injection vector through string-based query construction.

- Finding ID: `5e27f6c3c29d`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/models/sql/compiler.py:763`
- Scanner: bandit

```text
762                         sub_params.extend(subparams)
763                 return "SELECT %s FROM (%s) subquery" % (
764                     ", ".join(sub_selects),
765                     " ".join(result),
766                 ), tuple(sub_params + params)
767
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:763 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:763 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 300. Possible SQL injection vector through string-based query construction.

- Finding ID: `dad37abc89b9`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/models/sql/compiler.py:1682`
- Scanner: bandit

```text
1681     def _as_sql(self, query):
1682         result = ["DELETE FROM %s" % self.quote_name_unless_alias(query.base_table)]
1683         where, params = self.compile(query.where)
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:1682 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:1682 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 301. Possible SQL injection vector through string-based query construction.

- Finding ID: `21db3e22cc21`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/models/sql/compiler.py:1705`
- Scanner: bandit

```text
1704             sql, params = innerq.get_compiler(connection=self.connection).as_sql()
1705             innerq = RawSQL("SELECT * FROM (%s) subquery" % sql, params)
1706         outerq.add_filter("pk__in", innerq)
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:1705 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:1705 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 302. Possible SQL injection vector through string-based query construction.

- Finding ID: `d4afe0940e06`
- Category: Bandit B608
- Severity: Medium
- Confidence: Low
- Location: `django/db/models/sql/compiler.py:1862`
- Scanner: bandit

```text
1861         ).as_sql(with_col_aliases=True)
1862         sql = "SELECT %s FROM (%s) subquery" % (sql, inner_query_sql)
1863         params = params + inner_query_params
```

Scanner evidence: Bandit test `B608` (hardcoded_sql_expressions) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/db/models/sql/compiler.py:1862 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/db/models/sql/compiler.py:1862 |
| bandit | risky_sink | Supported | low | Bandit test `B608` (hardcoded_sql_expressions) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 303. Possible hardcoded password: 'CSRF token missing.'

- Finding ID: `9d4936a5f63f`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/middleware/csrf.py:33`
- Scanner: bandit

```text
32 REASON_NO_CSRF_COOKIE = "CSRF cookie not set."
33 REASON_CSRF_TOKEN_MISSING = "CSRF token missing."
34 REASON_MALFORMED_REFERER = "Referer checking failed - Referer is malformed."
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/middleware/csrf.py:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/middleware/csrf.py:33 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 304. Possible hardcoded password: 'POST'

- Finding ID: `1f0532ec5283`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/middleware/csrf.py:332`
- Scanner: bandit

```text
331     def _bad_token_message(self, reason, token_source):
332         if token_source != "POST":
333             # Assume it is a settings.CSRF_HEADER_NAME value.
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/middleware/csrf.py:332 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/middleware/csrf.py:332 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 305. Possible hardcoded password: ''

- Finding ID: `5ab236e9e13d`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/middleware/csrf.py:354`
- Scanner: bandit

```text
353         # Check non-cookie token for match.
354         request_csrf_token = ""
355         if request.method == "POST":
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/middleware/csrf.py:354 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/middleware/csrf.py:354 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 306. Possible hardcoded password: ''

- Finding ID: `bcc643bc5a75`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/middleware/csrf.py:365`
- Scanner: bandit

```text
364 
365         if request_csrf_token == "":
366             # Fall back to X-CSRFToken, to make things easier for AJAX, and
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/middleware/csrf.py:365 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/middleware/csrf.py:365 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 307. Possible hardcoded password: 'POST'

- Finding ID: `02306d3d1d61`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/middleware/csrf.py:374`
- Scanner: bandit

```text
373         else:
374             token_source = "POST"
375
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/middleware/csrf.py:374 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/middleware/csrf.py:374 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 308. Possible hardcoded password: 'NOTPROVIDED'

- Finding ID: `74bc2f1d34ee`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/template/defaulttags.py:73`
- Scanner: bandit

```text
72         if csrf_token:
73             if csrf_token == "NOTPROVIDED":
74                 return format_html("")
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/defaulttags.py:73 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/defaulttags.py:73 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 309. 使用弱加密算法或不安全哈希

- Finding ID: `9e5d4dbf7d9f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/template/loaders/cached.py:96`
- Scanner: rule-based-scanner

```text
return hashlib.sha1("|".join(values).encode()).hexdigest()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/loaders/cached.py:96 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/loaders/cached.py:96 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 310. Possible hardcoded password: 'is'

- Finding ID: `ba7cb4e655a2`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/template/smartif.py:164`
- Scanner: bandit

```text
163             token = tokens[i]
164             if token == "is" and i + 1 < num_tokens and tokens[i + 1] == "not":
165                 token = "is not"
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/smartif.py:164 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/smartif.py:164 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 311. Possible hardcoded password: 'is not'

- Finding ID: `91f57dd71bb9`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/template/smartif.py:165`
- Scanner: bandit

```text
164             if token == "is" and i + 1 < num_tokens and tokens[i + 1] == "not":
165                 token = "is not"
166                 i += 1  # skip 'not'
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/smartif.py:165 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/smartif.py:165 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 312. Possible hardcoded password: 'not'

- Finding ID: `45dc404e4f19`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/template/smartif.py:167`
- Scanner: bandit

```text
166                 i += 1  # skip 'not'
167             elif token == "not" and i + 1 < num_tokens and tokens[i + 1] == "in":
168                 token = "not in"
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/smartif.py:167 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/smartif.py:167 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 313. Possible hardcoded password: 'not in'

- Finding ID: `bd5e0cc0557a`
- Category: Bandit B105
- Severity: Low
- Confidence: Medium
- Location: `django/template/smartif.py:168`
- Scanner: bandit

```text
167             elif token == "not" and i + 1 < num_tokens and tokens[i + 1] == "in":
168                 token = "not in"
169                 i += 1  # skip 'in'
```

Scanner evidence: Bandit test `B105` (hardcoded_password_string) reported this issue.

Recommendation: 复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | bandit | django/template/smartif.py:168 |
| 存在危险 Sink 或安全敏感操作 | Supported | bandit | Bandit test `B105` (hardcoded_password_string) reported this issue. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| bandit | location | Supported | low | django/template/smartif.py:168 |
| bandit | risky_sink | Supported | low | Bandit test `B105` (hardcoded_password_string) reported this issue. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 314. 使用弱加密算法或不安全哈希

- Finding ID: `a8b6125a35d5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/cache.py:122`
- Scanner: rule-based-scanner

```text
response.headers["ETag"] = quote_etag(hashlib.md5(response.content).hexdigest())
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/cache.py:122 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/cache.py:122 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 315. 使用弱加密算法或不安全哈希

- Finding ID: `838936e44608`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/cache.py:348`
- Scanner: rule-based-scanner

```text
ctx = hashlib.md5()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/cache.py:348 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/cache.py:348 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 316. 使用弱加密算法或不安全哈希

- Finding ID: `b1f3f8af9eb9`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/cache.py:353`
- Scanner: rule-based-scanner

```text
url = hashlib.md5(request.build_absolute_uri().encode("ascii"))
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/cache.py:353 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/cache.py:353 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 317. 使用弱加密算法或不安全哈希

- Finding ID: `9e549a4ecd91`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `django/utils/cache.py:365`
- Scanner: rule-based-scanner

```text
url = hashlib.md5(request.build_absolute_uri().encode("ascii"))
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/utils/cache.py:365 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/utils/cache.py:365 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 318. 敏感数据可能写入日志或错误响应

- Finding ID: `d301e3af56cf`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `django/template/base.py:484`
- Scanner: rule-based-scanner

```text
raise self.error(token, e)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/base.py:484 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/base.py:484 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 319. 敏感数据可能写入日志或错误响应

- Finding ID: `36debd5d6300`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `django/template/base.py:491`
- Scanner: rule-based-scanner

```text
raise self.error(token, "Empty block tag on line %d" % token.lineno)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/base.py:491 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/base.py:491 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 320. 敏感数据可能写入日志或错误响应

- Finding ID: `e59dc178c872`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `django/template/base.py:513`
- Scanner: rule-based-scanner

```text
raise self.error(token, e)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/base.py:513 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/base.py:513 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 321. 敏感数据可能写入日志或错误响应

- Finding ID: `7c879bc86315`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `django/template/base.py:543`
- Scanner: rule-based-scanner

```text
def error(self, token, e):
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/base.py:543 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/base.py:543 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 322. 敏感数据可能写入日志或错误响应

- Finding ID: `61156fe0686c`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `django/template/base.py:581`
- Scanner: rule-based-scanner

```text
raise self.error(token, msg)
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | django/template/base.py:581 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | django/template/base.py:581 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
