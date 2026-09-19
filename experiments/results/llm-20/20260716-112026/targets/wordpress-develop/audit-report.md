# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\wordpress-develop-trunk`
- Source files: 2757
- Languages: JavaScript(313), PHP(2439), Python(2), SQL(1), Shell(2)
- Frameworks: Express
- Dependency files: composer.json, package-lock.json, package.json, src/wp-content/themes/twentynineteen/package-lock.json, src/wp-content/themes/twentynineteen/package.json, src/wp-content/themes/twentytwenty/package-lock.json, src/wp-content/themes/twentytwenty/package.json, src/wp-content/themes/twentytwentyone/package-lock.json, src/wp-content/themes/twentytwentyone/package.json, src/wp-includes/sodium_compat/composer.json
- Entry points: 300
- Symbols indexed: 500
- Data-flow facts: 7

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 446
- Critical / High: 128
- Priority triage: 13
- Verified / Confirmed: 0
- Rejected: 2
- Filtering statistics: `{"raw": 534, "after_filter": 479, "after_dedup": 456, "security": 446, "quality": 10, "priority": 13, "review": 115, "context": 318}`
- LLM budget record: `{"total_calls": 18, "total_cost_cny": 0.0866, "total_input_tokens": 32237, "total_output_tokens": 8627, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 6, "input_tokens": 3877, "output_tokens": 2687, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 6, "input_tokens": 10714, "output_tokens": 3194, "cost_cny": 0.0172}, "deepseek-v4-pro": {"calls": 6, "input_tokens": 17646, "output_tokens": 2746, "cost_cny": 0.0694}}, "by_role": {"xfyun:auditor": {"calls": 6, "input_tokens": 3877, "output_tokens": 2687, "cost_cny": 0.0}, "deepseek:critic": {"calls": 6, "input_tokens": 10714, "output_tokens": 3194, "cost_cny": 0.0172}, "deepseek:judge": {"calls": 6, "input_tokens": 17646, "output_tokens": 2746, "cost_cny": 0.0694}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | skipped | 未检索到该项目的审计历史记忆。 |
| recon-agent | repository_analysis | completed | 识别 2757 个源码文件、10 个依赖文件、300 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: compose / Express; 启动命令: docker compose -f docker-compose.yml up --build; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 446 个候选风险。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | f9a15bcf619b: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | 9518af0d65d9: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=needs_manual_review/Medium |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| llm-auditor-agent | llm_review | completed | target=propagation; cost=medium; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 47246171d822: 3 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | f1c7d4dac94e: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 3de0a05db546: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | edb615116f60: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 1a1fb30ce1a4: 1 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c49b835adda 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3049dd292b9a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，79a99f3eb25e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9708baf7ae50 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3d138505702 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，83d9cf6437a2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3754e835df4e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4f86fe51ed8c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69695396c76f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7361986a640e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad65c103bcd6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb93cfa10bc6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，50d932fd80d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7ccf94815b0a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f5abcdc21e69 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b67e2f0b5cea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa099dfd8a5a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bb0c11d29f63 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e2cda316284 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4466a482be6d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，70fa56e5dc0c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d8745f9fceda 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3bac1e1516b9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd2686e2ffb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e7dad6d5766 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3cb2753908e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，70ac82405a72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9704b578b27d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e77859113c0e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7b159d949ec5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1a0dc328b725 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0bbb66233fb1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，225ed8c95f0f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d9753b982cb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，44a844798fd2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，244f3e99f000 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69ea2375cdec 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eac761246b5a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e62f5aacd66f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4624e1f3a45f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，427f20927d0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，96d62d433c60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1666199d8abb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，98785aca5455 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，08f86cf04888 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c3f3cf6940e6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bccd48a4a4a9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9f5620a7ed66 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，54458a4e56cd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a209d4c25daf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，976fdf6f4196 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6762b4ec15aa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，837ee11a4cd5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2fa5584d567a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e0417067c6b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5878a269fd16 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bdc84f5362dd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，80931153600f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e9322d33902c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd00903c87fa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，99f59c947a9d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5f08af256428 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e28c14c9c229 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7ad2d3372d86 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d790d324dda2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85f6f3d43493 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dfd5f99c70da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97370c022eac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，48ea1a5216dc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8fb3c9a3c0ba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4bab5d5fe32e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ab080dce51c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a84dc2c9ca1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a13f2f367413 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，516fb1ea570b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fef0928fc923 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7ca395ef4b1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d9b18a45dd2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，734459eeb2ae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，81e83c0a2144 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c4b658920917 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dc3e839e92f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a8b44084b757 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，22c3c607434b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d282c38570c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9c39fff02b3f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，79f76c93c5ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，44d9f6cc31a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b93c3e4fe18b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，25b79ffc8bc0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，23d10c4c6094 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41f5304761e2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，275ae3b768ba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，87f28f3e52ae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9278988482d0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，369f21ceac9b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4160d7eca2af 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd78fdb25b75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，517c4b7ea223 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，994ebe303c37 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，30fd97182195 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af329fe1916e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45b9ae3fbf2f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，27e89c5e688c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a34321bd327f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cffe256d1142 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9226adff03f0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，548b872f80f6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，335f8bebf3a4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c54ba5d9516 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd8b689a6cf0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d3152ad039e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0009bb66f616 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，103ae440d5f9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6d32377c4f83 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a074bd1c73b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fa968d2f1264 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0d299fa39cae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0813feb24861 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b1285629e27e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d0b07db8d406 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，51c4e4d2b32d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2f1ff101d41 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，08794aa3738f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17922a488e75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4a6c47cc0d6f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，51d88cf57f91 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ad6c8587e41 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，35445bb76bfe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6eb13cea2006 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6933e5d23eb0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，56f653502aef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2923034a01ce 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，898f730e61f0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb7754e7f4d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6cb367e2c61 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，077c2c7dd8eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb2b9a2090ed 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41dd09ef78f1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9655887839ff 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e48b7657932 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e35d1c34b91d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2746460a25eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，82bfabeb596a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3acd991504e5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cde7e598d748 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，499618cc1cd5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cdb8617ac070 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ece72753dff9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a39fea4d0d74 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，542807828d0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d4ac9e79d411 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ab91634adbe6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8baa7b70a8e8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，669dce29486f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9aaaef4b577d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f448d84d2336 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ce0f0f67456b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，da2cdc1e7936 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8dbe3f52b7a2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e2c170b638c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ec3985ac8de6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，25401447307f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，72509f639430 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，54fac591864b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3dae90f7aa1c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2067a162a676 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c95ee9786eff 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1faddc10468a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8ec7dc58f63d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，80276aec2501 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，555779e29b90 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d04649a61441 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，16440ea33ff0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，698f18ebd9da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b9cc3df035e4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c22cc1492116 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，16d7424e4dd0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e298a3203c8d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，481b4852dc62 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，753f1e91cb17 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，83791c035163 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，897145f4f569 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eefea5641f4a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，981e143da368 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e1976fe25203 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ce40b184a988 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff4bc61a51aa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，521fd881f1c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0a6e8663230d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，22f0e945f9c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3675604265a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d08c77abc114 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，569c39e939f6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7dda402b0211 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1738b3c7fa4f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c4299c6e07c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，112c62cea149 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2f36c4bb0d23 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0e9dc7fb6f9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c638e2e84433 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e62896e79fb8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb23bb27302a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，654195df0c04 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，972865f8a059 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，033dbeedf2ac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eae77d1ca28b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，128e528d8ca3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fc8fb2dfe20f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cf28f428e862 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，30872037c914 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，382c9b25ce7a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f20bf0169849 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1240a80e64f0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，11003a9135c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e1a7eee7e34 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，148f671ab983 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c847415fd4e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ca6776c2c210 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，80db8f1a4b4a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ef8190a1beac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ed46dcd590f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，df60185bfc85 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57542d26c3a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4af1ebcfba5d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0540a94e4c63 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，992c316cbc3d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5ba207995418 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57e5fed09e80 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6a94ba7fc36e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41351c7b6b9b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，370b72c7db5c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，98521e328bf8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ee71e8e176f1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a1b05625b20c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4149906af53e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8240823210b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f8ef90bfaa1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c66a425e27ce 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8041bdddfeda 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，283141e1980e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，03427dbc2f6f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，865b797d8086 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8027283a35bb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9849a5a5d008 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a4e15b9fe867 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8203f0387c67 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b9788774a9f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0eb0cbc2a4fe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，638fd6f6815d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3130196a5c33 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4edcaa6f5234 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2bf417f2fd73 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e5c3ce1cac8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5389f1ccd225 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，22a1da91aec2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，52cba0cd655e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，72edc30f257d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，72a48446b76a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69f85a104792 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，39a1ae9d44a9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2076407fcb7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，65822b7c56fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5fe3d1380475 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17032f89bef5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a8ff4e7bd042 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6112e22b2d87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，96dbd6994448 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f68ffcb8e6f5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，41cf4df3639a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e837103ced61 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1022433fd021 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，972fa8bbb954 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e82d9c3268a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，866d463de02c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3fbd099a2f52 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d265c84acd1f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b0da439a6d4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，35d0eae881fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d78bd3ea78ac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2d53267d8b7a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，620126184ec9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，646e49a3d620 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e418737e512 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6026d8c63b43 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9331a298c801 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4cfed2dc1fc5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，49c7516c0f3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d5a23bb8484 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7bcb63ea928d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，812abce9dd32 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，11d16483422e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6c88252b0f4b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b5bbc1dc1caf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，316451d9fef5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a3137737e105 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd0df3f131c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d918e2635035 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3f61d72beb29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a1c08cb88c16 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，46cfb09da216 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，34d3716f1baa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，231d8ecee810 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c9383990b41f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9daf97763bbb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c8e5d16768a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，12b2abd201f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9215a607d5c1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad0bdeee572c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，426fbf9e4967 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f62ea120f5f3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d48052bf993a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，28a27d8da33c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，298ecf121245 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，280caae10ab6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ddb3e6972aa5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7b9be2151b10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1ddc0d1532bc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cc3503c9efd1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9a9d234f1fcb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb4459e87d61 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，be415b4153a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5ba32ef21582 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3f73540d5bbf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c1475ef2a2ba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，07e1b0008b31 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ead0e8802660 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，413a7c1aa1f9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6e988a1d3082 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f92992598245 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，96b1342bff52 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，924e515875b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c75d1ed21363 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bbed579faf89 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e893775540b1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5774a7b83730 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6955dd99d6a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45ac69aed3b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，333b44709d83 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，76f8f70ee110 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，48930665da73 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad646d161c8e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e47ac006cd2f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，129779ac2ed6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7eb843248926 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0002c2ddb8e5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2c898d592fcf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3f7c8022866 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，83a52e99d3bb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cbb4de0ec435 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，319545226f33 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c2f2165f1dc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，adf1065edd07 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5f2003b1d767 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a464fc29915f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f6eca6591c3c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7a915619341a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，03ee75fc2d22 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ccb88c55b26f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，49b06104ef04 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a38a753bd76d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64056a76413c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7db238da39c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，55e36bae5f84 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9f6b41c0eb40 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，51ecfbad6c87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c120fa711963 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4cf2554d0547 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a9083ab0c8f7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f8b11774372b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad97942e1076 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e99a696d8b3d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5fe547306f6d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4006513217e8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c1b879fc5b96 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fd9d3fd4c61b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，26e35472a4a7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af8077e8980f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，925165ef23e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3f049186ceea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a743f246889 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d4b03d33032f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1bf82f4050f3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3a72c2ca23db 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7eb9d80f27d1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6d2966ab1a57 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a2763d1dbb0a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ffec0d4fecd4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，270e52da0183 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9b8be36fe4b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，84d49553f5c5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1397b261f075 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，160c83d1e8b6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，306f97ad6419 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1122df614c1a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ebd77f08d92f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13ac01b9d017 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5d3fb0ae5ee6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13b9bb3d8c95 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e099e8674040 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，83d9371784c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9610b83dd140 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d2c55bdea467 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aee05fb4affb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，342248c953d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6980a0fffe5c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2f0eb4cbb76f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，91d65da14d70 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d7cb5024d846 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6ef8647d7ea2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ace1f2d48e80 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fc0baf10dfb5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，14dbcc96211e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57100970f2f2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9be102985b01 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fa97c2d88ace 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，febc7bc0ec76 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，38752c7ad19d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ca24ca77c0d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，100493003abb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，db0d0b5d69f1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，38ede0be4bde 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a0be9ed194a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8649f9519a85 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，840704db6b37 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，616eca4e6d72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，132e2513d182 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dfdda58119e6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ea302d3992f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，543b8524d6f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6e1ebf683116 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0191bd9e8cdc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ef57cc2128d4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13dd33105c6a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，112b8e033203 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，319efcb01789 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c8439b024acc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2f113a61bfe4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2ef106e5cd4b 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 446
- Reviewed findings: 6
- Validation artifacts: 0
- Evidence graphs: 446
- Evidence ledger entries: 924

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 300 | 24.36s | Rule scanner completed with 300 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\wordpress-develop\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 233 | 89.13s | Semgrep completed with 233 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\wordpress-develop\tool-execution\semgrep-execution.json |
| gitleaks | completed | 1 | 2.99s | Gitleaks completed with 1 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\wordpress-develop\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Insecure Deserialization | `src/wp-admin/includes/upgrade.php` | 2386 | 不安全反序列化可能触发代码执行 | Rejected | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/SimplePie/Cache/File.php` | 126 | 不安全反序列化可能触发代码执行 | Rejected | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/SimplePie/Cache/Memcache.php` | 131 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/SimplePie/Cache/Memcached.php` | 122 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/SimplePie/Cache/MySQL.php` | 318 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/SimplePie/Cache/MySQL.php` | 366 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/SimplePie/Cache/Redis.php` | 122 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/blocks/legacy-widget.php` | 40 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/class-wp-customize-widgets.php` | 1474 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/functions.php` | 650 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/rest-api/endpoints/class-wp-rest-widget-types-controller.php` | 487 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/rest-api/endpoints/class-wp-rest-widgets-controller.php` | 584 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/wp-includes/rss.php` | 803 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/js/_enqueues/lib/lists.js` | 209 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/js/_enqueues/lib/lists.js` | 337 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/js/_enqueues/lib/lists.js` | 428 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/js/_enqueues/lib/lists.js` | 523 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/wp-includes/Requests/src/Utility/FilteredIterator.php` | 96 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/wp-includes/rss.php` | 802 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `.github/workflows/failed-workflow.yml` | 37 | Using variable interpolation `${{...}}` with `github` context data in a `actions/github-script`'s `script:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/install-testing.yml` | 76 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `.github/workflows/phpunit-tests.yml` | 42 | This workflow uses `secrets: inherit` to pass all of the calling workflow's secrets to a reusable workflow. This violates the principle of least privilege because the called workflow receives access to every secret in the repository, not just the ones it needs. If the called workflow is compromised or sourced from a third party, an attacker gains access to all repository secrets. Instead, explicitly pass only the secrets that the called workflow requires using the `secrets:` map, e.g. `secrets: { MY_SECRET: ${{ secrets.MY_SECRET }} }`. | Needs Verification | 0.33 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `.github/workflows/phpunit-tests.yml` | 94 | This workflow uses `secrets: inherit` to pass all of the calling workflow's secrets to a reusable workflow. This violates the principle of least privilege because the called workflow receives access to every secret in the repository, not just the ones it needs. If the called workflow is compromised or sourced from a third party, an attacker gains access to all repository secrets. Instead, explicitly pass only the secrets that the called workflow requires using the `secrets:` map, e.g. `secrets: { MY_SECRET: ${{ secrets.MY_SECRET }} }`. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `.github/workflows/slack-notifications.yml` | 67 | Using variable interpolation `${{...}}` with `github` context data in a `actions/github-script`'s `script:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/slack-notifications.yml` | 149 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/slack-notifications.yml` | 158 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/upgrade-testing-run.yml` | 72 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/upgrade-testing-run.yml` | 76 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/upgrade-testing-run.yml` | 82 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/upgrade-testing-run.yml` | 88 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/comment.php` | 284 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/comment.php` | 359 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/edit-tags.php` | 112 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/edit-tags.php` | 168 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 732 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 791 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 819 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 845 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Review | 0.50 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 2735 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 2765 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 2870 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 2916 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 3110 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 3202 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 3258 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 3967 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 4432 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ajax-actions.php` | 4728 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/wp-admin/includes/class-wp-debug-data.php` | 664 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/class-wp-list-table.php` | 734 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/includes/ms.php` | 939 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/link.php` | 85 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/link.php` | 94 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/network/site-settings.php` | 124 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/network/sites.php` | 166 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/network/themes.php` | 93 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/plugins.php` | 166 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/plugins.php` | 377 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/post.php` | 211 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/post.php` | 225 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/post.php` | 305 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/post.php` | 334 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/setup-config.php` | 334 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/themes.php` | 57 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update-core.php` | 1198 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update-core.php` | 1239 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update-core.php` | 1324 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 44 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 71 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 85 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 87 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 137 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 222 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 245 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 289 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/update.php` | 362 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | SQL Injection | `src/wp-admin/user-edit.php` | 165 | PHP SQL 查询疑似拼接请求参数 | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/users.php` | 186 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/widgets-form.php` | 126 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-admin/widgets-form.php` | 349 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/ID3/getid3.lib.php` | 1787 | Backticks use may lead to command injection vulnerabilities. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/ID3/getid3.php` | 488 | Backticks use may lead to command injection vulnerabilities. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/ID3/getid3.php` | 1807 | Backticks use may lead to command injection vulnerabilities. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/ID3/getid3.php` | 1818 | Backticks use may lead to command injection vulnerabilities. | Needs Verification | 0.33 |
| High | review | CWE-697: Incorrect Comparison | `src/wp-includes/ID3/module.audio-video.matroska.php` | 1390 | Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/PHPMailer/PHPMailer.php` | 1763 | Executing non-constant commands. This can lead to command injection. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/PHPMailer/PHPMailer.php` | 1789 | Executing non-constant commands. This can lead to command injection. | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/wp-includes/SimplePie/Cache/MySQL.php` | 131 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/wp-includes/SimplePie/Cache/MySQL.php` | 142 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/Text/Diff/Engine/shell.php` | 50 | Executing non-constant commands. This can lead to command injection. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-includes/class-snoopy.php` | 1018 | Executing non-constant commands. This can lead to command injection. | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/wp-includes/class-snoopy.php` | 1018 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | CWE-697: Incorrect Comparison | `src/wp-includes/class-wp-query.php` | 1905 | Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues | Needs Verification | 0.33 |
| High | review | CWE-697: Incorrect Comparison | `src/wp-includes/general-template.php` | 2145 | Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-includes/general-template.php` | 2283 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-includes/general-template.php` | 2301 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-includes/general-template.php` | 2309 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/wp-includes/general-template.php` | 2350 | User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library. | Needs Verification | 0.33 |
| High | review | CWE-697: Incorrect Comparison | `src/wp-includes/ms-functions.php` | 344 | Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `tools/local-env/scripts/install.js` | 49 | Detected calls to child_process from a function argument `cmd`. This could lead to a command injection if the input is user controllable. Try to avoid calls to child_process, and if it is needed ensure user input is correctly sanitized or sandboxed. | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `tools/local-env/scripts/start.js` | 44 | Detected calls to child_process from a function argument `info`. This could lead to a command injection if the input is user controllable. Try to avoid calls to child_process, and if it is needed ensure user input is correctly sanitized or sandboxed. | Needs Verification | 0.33 |
| High | review | File Upload | `src/wp-admin/includes/class-custom-background.php` | 536 | 文件上传可能缺少类型和大小校验 | Needs Verification | 0.33 |
| High | review | File Upload | `src/wp-admin/includes/class-custom-image-header.php` | 974 | 文件上传可能缺少类型和大小校验 | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 87 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 89 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 119 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 122 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 212 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 230 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 248 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 285 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 288 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 379 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 400 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 404 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 415 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 438 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 469 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 472 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 524 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 536 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 628 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 764 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 770 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 772 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 827 | FTP allows for unencrypted file transfers. Consider using an encrypted alternative. | Needs Verification | 0.33 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `src/wp-includes/Requests/src/Transport/Curl.php` | 194 | SSL verification is disabled but should not be (currently CURLOPT_SSL_VERIFYPEER= 0) | Needs Verification | 0.33 |
| High | review | CWE-200: Exposure of Sensitive Information to an Unauthorized Actor | `src/wp-includes/functions.php` | 6081 | The 'phpinfo' function may reveal sensitive information about your environment. | Needs Verification | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `.devcontainer/docker-compose.yml` | 4 | Service 'app' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `.devcontainer/docker-compose.yml` | 17 | Service 'db' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `.github/dependabot.yml` | 6 | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown | Candidate | 0.33 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `.npmrc` | 1 | This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/ | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 8 | Service 'wordpress-develop' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 36 | Service 'php' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 67 | Service 'mysql' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 95 | Service 'cli' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 125 | Service 'memcached' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/js/_enqueues/admin/postbox.js` | 390 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-345: Insufficient Verification of Data Authenticity | `src/js/_enqueues/lib/embed-template.js` | 14 | The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/js/_enqueues/lib/image-edit.js` | 563 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/js/_enqueues/wp/autosave.js` | 205 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/js/_enqueues/wp/customize/nav-menus.js` | 50 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/js/_enqueues/wp/editor/base.js` | 681 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/js/_enqueues/wp/embed.js` | 99 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-345: Insufficient Verification of Data Authenticity | `src/js/_enqueues/wp/embed.js` | 109 | The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-admin/admin.php` | 80 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/admin.php` | 265 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/admin.php` | 266 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/admin.php` | 290 | File name based on user input risks server-side request forgery. | Needs Review | 0.50 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/admin.php` | 364 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-admin/includes/ajax-actions.php` | 516 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `src/wp-admin/includes/ajax-actions.php` | 1594 | <- A new object is created where the class name is based on user input. This could lead to remote code execution, as it allows to instantiate any class in the application. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/includes/ajax-actions.php` | 5020 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/includes/ajax-actions.php` | 5210 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/includes/class-custom-image-header.php` | 849 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/includes/class-custom-image-header.php` | 878 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/includes/class-custom-image-header.php` | 1092 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-file-upload-upgrader.php` | 129 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 2243 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 2271 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 2326 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 2903 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4040 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4880 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4895 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4913 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4924 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4940 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4966 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 4978 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 5242 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-pclzip.php` | 5665 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-direct.php` | 382 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 142 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 148 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 160 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 193 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 206 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpext.php` | 215 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php` | 146 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php` | 154 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php` | 171 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php` | 204 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php` | 215 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php` | 229 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/includes/class-wp-list-table.php` | 734 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/class-wp-upgrader.php` | 386 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-admin/includes/file.php` | 338 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 1019 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 1182 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 1212 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 1239 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 1250 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 1330 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/file.php` | 2283 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/media.php` | 1062 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-admin/includes/ms.php` | 745 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/includes/post.php` | 444 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/privacy-tools.php` | 570 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-admin/includes/privacy-tools.php` | 573 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/network/site-settings.php` | 128 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/plugin-editor.php` | 117 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/plugin-editor.php` | 170 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/plugin-editor.php` | 222 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/plugin-editor.php` | 230 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-admin/plugin-editor.php` | 302 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/wp-admin/widgets-form.php` | 291 | Callable based on user input risks remote code execution. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-content/plugins/hello.php` | 49 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `src/wp-content/themes/twentytwenty/.npmrc` | 1 | This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/ | Candidate | 0.33 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `src/wp-content/themes/twentytwentyone/.npmrc` | 1 | This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/ | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/ID3/getid3.lib.php` | 1530 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/ID3/getid3.php` | 1842 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/ID3/getid3.php` | 1843 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/ID3/getid3.php` | 2458 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/ID3/module.audio-video.riff.php` | 1980 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-includes/PHPMailer/PHPMailer.php` | 2796 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/PHPMailer/PHPMailer.php` | 3064 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/PHPMailer/PHPMailer.php` | 3067 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/PHPMailer/PHPMailer.php` | 3073 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/SimplePie/Cache/File.php` | 160 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/Text/Diff/Engine/shell.php` | 51 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/Text/Diff/Engine/shell.php` | 52 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/class-snoopy.php` | 1084 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-includes/class-wp-customize-manager.php` | 4338 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/customize/class-wp-customize-code-editor-control.php` | 94 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 2284 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 2287 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/functions.php` | 2300 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/functions.php` | 7548 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7775 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7776 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7777 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7778 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7779 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7780 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7781 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/functions.php` | 7782 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/functions.php` | 8237 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Open Redirect | `src/wp-includes/ms-deprecated.php` | 295 | 重定向 URL 可能由外部输入控制 | Candidate | 0.40 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-includes/ms-files.php` | 27 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-includes/ms-files.php` | 34 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-includes/ms-files.php` | 45 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-includes/ms-files.php` | 57 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | CWE-918: Server-Side Request Forgery (SSRF) | `src/wp-includes/ms-files.php` | 92 | File name based on user input risks server-side request forgery. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-includes/ms-functions.php` | 2109 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/ms-functions.php` | 2731 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/ms-site.php` | 873 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-includes/pluggable.php` | 2726 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php` | 1075 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/wp-includes/rest-api/endpoints/class-wp-rest-edit-site-export-controller.php` | 91 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-252: Unchecked Return Value | `src/wp-includes/sodium_compat/src/Compat.php` | 382 | The function `openssl_decrypt` returns either a string of the decrypted data on success or `false` on failure. If the failure case is not handled, this could lead to undefined behavior in your application. Please handle the case where `openssl_decrypt` returns `false`. | Candidate | 0.33 |
| Medium | context | Insecure Random | `src/wp-includes/widgets/class-wp-widget-custom-html.php` | 268 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/widgets/class-wp-widget-media-image.php` | 355 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/widgets/class-wp-widget-media.php` | 419 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `src/wp-includes/widgets/class-wp-widget-text.php` | 534 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `tools/release/sync-stable-blocks.js` | 101 | Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `tools/release/sync-stable-blocks.js` | 121 | Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `tools/webpack/development.js` | 24 | Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first. | Candidate | 0.33 |
| Medium | context | CSRF | `src/wp-activate.php` | 131 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/edit-form-comment.php` | 19 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/edit-tags.php` | 614 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/erase-personal-data.php` | 156 | 表单提交可能缺少 CSRF 保护 | Needs Review | 0.60 |
| Medium | context | CSRF | `src/wp-admin/export-personal-data.php` | 156 | 表单提交可能缺少 CSRF 保护 | Needs Review | 0.60 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-background.php` | 322 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-background.php` | 336 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-background.php` | 348 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-background.php` | 370 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-image-header.php` | 659 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-image-header.php` | 691 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-custom-image-header.php` | 930 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/class-wp-community-events.php` | 316 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/class-wp-community-events.php` | 318 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/class-wp-ms-themes-list-table.php` | 514 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/class-wp-plugins-list-table.php` | 990 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/class-wp-screen.php` | 1070 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/dashboard.php` | 247 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/dashboard.php` | 1198 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/dashboard.php` | 1298 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/dashboard.php` | 1814 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/file.php` | 527 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/image.php` | 524 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/import.php` | 143 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/media.php` | 2342 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/media.php` | 2411 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/media.php` | 2578 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/media.php` | 2884 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/misc.php` | 1468 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/misc.php` | 1588 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/ms.php` | 872 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/network.php` | 172 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/plugin-install.php` | 246 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/plugin-install.php` | 355 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/plugin-install.php` | 427 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/plugin.php` | 1348 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/post.php` | 2359 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/schema.php` | 1113 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/template.php` | 1027 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/theme-install.php` | 198 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/includes/upgrade.php` | 963 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/includes/widgets.php` | 207 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/install.php` | 111 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/install.php` | 346 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/media-new.php` | 76 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/ms-delete-site.php` | 120 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/my-sites.php` | 99 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/nav-menus.php` | 844 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/nav-menus.php` | 1057 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/nav-menus.php` | 1068 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/settings.php` | 154 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/site-info.php` | 160 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/site-new.php` | 207 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/site-settings.php` | 118 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/site-themes.php` | 246 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/site-users.php` | 298 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/site-users.php` | 317 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/sites.php` | 194 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/sites.php` | 407 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/themes.php` | 176 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/themes.php` | 196 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/themes.php` | 474 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/network/users.php` | 315 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-discussion.php` | 42 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-general.php` | 70 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-media.php` | 52 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-permalink.php` | 219 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-permalink.php` | 475 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-permalink.php` | 507 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-permalink.php` | 542 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-privacy.php` | 273 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-privacy.php` | 296 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-reading.php` | 63 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options-writing.php` | 65 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/options.php` | 387 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/plugin-editor.php` | 284 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/plugins.php` | 398 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/plugins.php` | 416 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/plugins.php` | 791 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/setup-config.php` | 133 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/setup-config.php` | 221 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/theme-editor.php` | 310 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/update-core.php` | 159 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/update-core.php` | 494 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/update-core.php` | 580 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/update-core.php` | 670 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-admin/update-core.php` | 758 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/update-core.php` | 828 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/users.php` | 335 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/users.php` | 513 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/widgets-form.php` | 287 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/widgets-form.php` | 481 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-admin/widgets-form.php` | 564 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-content/themes/twentyeleven/inc/theme-options.php` | 353 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-content/themes/twentytwentyone/inc/template-functions.php` | 423 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ID3/module.tag.apetag.php` | 314 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ID3/module.tag.id3v2.php` | 1474 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/PHPMailer/SMTP.php` | 648 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/PHPMailer/SMTP.php` | 656 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Author.php` | 102 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Cache/Memcache.php` | 99 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Cache/Memcached.php` | 95 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Caption.php` | 120 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Category.php` | 115 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Copyright.php` | 92 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Credit.php` | 101 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Enclosure.php` | 271 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Item.php` | 116 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Rating.php` | 92 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Restriction.php` | 101 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/SimplePie/Source.php` | 73 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/block-supports/elements.php` | 19 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/block-supports/settings.php` | 21 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/bookmark.php` | 153 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-phpass.php` | 83 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-phpass.php` | 84 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-phpass.php` | 152 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-phpass.php` | 154 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-pop3.php` | 194 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-simplepie.php` | 745 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-snoopy.php` | 1218 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-comment-query.php` | 451 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-comment-query.php` | 1026 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-embed.php` | 235 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-network-query.php` | 249 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-oembed-controller.php` | 176 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-query.php` | 1130 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-query.php` | 1904 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-query.php` | 2817 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-query.php` | 3396 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-query.php` | 4879 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-recovery-mode-cookie-service.php` | 142 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-session-tokens.php` | 75 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-site-query.php` | 357 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-term-query.php` | 1178 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-text-diff-renderer-table.php` | 490 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-text-diff-renderer-table.php` | 491 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-text-diff-renderer-table.php` | 504 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-theme.php` | 280 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp-user-query.php` | 1057 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/class-wp.php` | 508 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-includes/comment-template.php` | 2701 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/cron.php` | 123 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/cron.php` | 301 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/cron.php` | 511 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/cron.php` | 611 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/cron.php` | 784 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/cron.php` | 1274 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/default-constants.php` | 250 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-includes/general-template.php` | 589 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/general-template.php` | 2059 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/general-template.php` | 2084 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/general-template.php` | 2108 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/general-template.php` | 2134 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/general-template.php` | 2173 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/general-template.php` | 2239 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/l10n.php` | 1190 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/link-template.php` | 1991 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/link-template.php` | 4502 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-blogs.php` | 135 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-blogs.php` | 153 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-blogs.php` | 269 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-files.php` | 58 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-functions.php` | 342 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-functions.php` | 361 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-functions.php` | 365 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-functions.php` | 788 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-functions.php` | 857 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-functions.php` | 2731 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/ms-site.php` | 992 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/pluggable.php` | 2577 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/pluggable.php` | 2726 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/pluggable.php` | 2727 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/pluggable.php` | 2728 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/pluggable.php` | 2729 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-includes/post-template.php` | 1768 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/post.php` | 5721 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/query.php` | 1156 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/query.php` | 1199 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php` | 1022 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/rest-api/endpoints/class-wp-rest-pattern-directory-controller.php` | 408 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/rest-api/endpoints/class-wp-rest-url-details-controller.php` | 442 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/rss.php` | 813 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/taxonomy.php` | 874 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/wp-includes/user.php` | 3685 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-signup.php` | 398 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-signup.php` | 625 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |
| Medium | context | CSRF | `src/wp-signup.php` | 768 | 表单提交可能缺少 CSRF 保护 | Candidate | 0.40 |

## Finding Details

### 1. 不安全反序列化可能触发代码执行

- Finding ID: `f9a15bcf619b`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-admin/includes/upgrade.php:2386`
- Scanner: multi-scanner

```text
if ( ! @unserialize( $value ) ) {
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-admin/includes/upgrade.php:2386 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | The unserialize call at line 2386 is used solely for a boolean check to determine if the value is a serialized string. The return value is not assigned to a variable or used to instantiate objects; it is only tested for truthiness. Even if a malicious serialized object is injected into the database, the unserialize operation will either succeed (returning an object) or fail (returning false). In both cases, the result is only used in the if condition, and no methods are called on the object. The object is immediately discarded after the expression. Therefore, no code execution or POP chain can be triggered. Additionally, the data source is the local database, requiring prior compromise to inject malicious data, which further reduces practical risk. This is a false positive. |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-admin/includes/upgrade.php:2386 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | The unserialize call at line 2386 is used solely for a boolean check to determine if the value is a serialized string. The return value is not assigned to a variable or used to instantiate objects; it is only tested for truthiness. Even if a malicious serialized object is injected into the database, the unserialize operation will either succeed (returning an object) or fail (returning false). In both cases, the result is only used in the if condition, and no methods are called on the object. The object is immediately discarded after the expression. Therefore, no code execution or POP chain can be triggered. Additionally, the data source is the local database, requiring prior compromise to inject malicious data, which further reduces practical risk. This is a false positive. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_multi_round | propagation | high | 0.33 → 0.33 | 0.0000 | 三轮 LLM 复核(auditor→critic→judge)验证传播路径 |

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
- Rationale: The unserialize call at line 2386 is used solely for a boolean check to determine if the value is a serialized string. The return value is not assigned to a variable or used to instantiate objects; it is only tested for truthiness. Even if a malicious serialized object is injected into the database, the unserialize operation will either succeed (returning an object) or fail (returning false). In both cases, the result is only used in the if condition, and no methods are called on the object. The object is immediately discarded after the expression. Therefore, no code execution or POP chain can be triggered. Additionally, the data source is the local database, requiring prior compromise to inject malicious data, which further reduces practical risk. This is a false positive.
- Risk adjustment: This finding is a false positive and does not require remediation.

Review evidence chain:

- 第一轮判断: 代码确实使用了不安全的 unserialize 函数，且数据源为数据库，存在历史渗透或二次反序列化利用的理论风险。但该代码位于 WordPress 核心的升级迁移流程中，仅在系统升级时执行一次，且数据源为本地数据库 sitemeta 表，攻击者难以直接控制输入，因此实际可利用性极低。
- 第二轮质疑: 第一轮结论高估了风险。该代码位于升级脚本中，仅执行一次，且 unserialize 的结果仅用于判断是否需要对值进行 stripslashes 处理，返回值未被使用或实例化。即使传入恶意序列化数据，unserialize 失败（返回 false）或成功（返回对象）都不会导致对象方法被调用或代码执行，因为结果仅用于布尔比较。此外，数据源为本地数据库，攻击者需具备数据库写权限，此时系统已受损。因此，这不是一个可利用的漏洞。
- Line 2386: if ( ! @unserialize( $value ) ) — the return value of unserialize is only used in a boolean context, not stored or used to call methods.
- Lines 2387-2390: Based on the boolean result, the code either applies stripslashes or not, then updates the database. No object methods are invoked.
- The code is part of an upgrade migration routine, executed only when the database version is below a certain threshold, not a regular request path.
- Data source is the wp_sitemeta table, requiring database write access to inject malicious content, which implies the system is already compromised.

Validation plan:

- In a test environment, insert a row into wp_sitemeta with a meta_value containing a malicious serialized object (e.g., with __wakeup or __destruct methods).
- Trigger the upgrade script by accessing wp-admin/upgrade.php or running wp core update-db.
- Monitor PHP error logs and system behavior for any signs of code execution or unexpected actions.
- Expected result: The script completes normally, the malicious object is unserialized but not used, and no harmful effects occur.

Possible false-positive conditions:

- unserialize 的返回值仅用于条件判断，未实例化或调用对象方法，因此无法触发 POP 链
- 即使反序列化成功，对象生命周期仅限于该表达式，随后被销毁，不会执行任意代码
- 升级脚本非用户可控的入口，攻击面极小
- 已有 @ 错误抑制符，反序列化失败不会中断流程
- The unserialize return value is only used for a boolean check, preventing any POP chain exploitation.
- Even if unserialize succeeds, the resulting object is not stored or used, so its methods are never called.
- The upgrade script is not a user-facing entry point and is rarely executed.
- The @ error suppression operator ensures that unserialize failures do not interrupt the script.

### 2. 不安全反序列化可能触发代码执行

- Finding ID: `9518af0d65d9`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/SimplePie/Cache/File.php:126`
- Scanner: multi-scanner

```text
return unserialize(file_get_contents($this->name));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/SimplePie/Cache/File.php:126 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 虽然存在unserialize调用，但攻击者无法控制缓存文件内容。缓存文件名由SimplePie内部基于feed URL的哈希生成，不可由外部用户控制；缓存文件存储在受保护的目录中，外部无法直接写入；save()方法写入的是SimplePie内部数据结构的序列化结果，不包含用户可控的序列化对象。因此，该反序列化点不可利用。 |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/File.php:126 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 虽然存在unserialize调用，但攻击者无法控制缓存文件内容。缓存文件名由SimplePie内部基于feed URL的哈希生成，不可由外部用户控制；缓存文件存储在受保护的目录中，外部无法直接写入；save()方法写入的是SimplePie内部数据结构的序列化结果，不包含用户可控的序列化对象。因此，该反序列化点不可利用。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_multi_round | propagation | high | 0.33 → 0.33 | 0.0000 | 三轮 LLM 复核(auditor→critic→judge)验证传播路径 |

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
- Rationale: 虽然存在unserialize调用，但攻击者无法控制缓存文件内容。缓存文件名由SimplePie内部基于feed URL的哈希生成，不可由外部用户控制；缓存文件存储在受保护的目录中，外部无法直接写入；save()方法写入的是SimplePie内部数据结构的序列化结果，不包含用户可控的序列化对象。因此，该反序列化点不可利用。
- Risk adjustment: 该问题应标记为信息性(Info)，无需修复。

Review evidence chain:

- 第一轮判断: 代码确实使用了不安全的 unserialize 函数，存在潜在的对象注入风险，但该漏洞的实际可利用性完全取决于攻击者是否能控制缓存文件的内容。由于这是 WordPress 内置的 SimplePie 缓存组件，缓存文件路径和内容通常由内部 RSS 抓取逻辑生成，外部直接控制缓存文件的可能性较低，需要人工确认是否存在文件写入与反序列化的危险联动。
- 第二轮质疑: 第一轮结论高估了风险。虽然存在unserialize调用，但攻击者无法控制缓存文件内容：缓存文件名由SimplePie内部基于feed URL生成的哈希决定，且文件存储在WordPress上传目录下的受保护子目录中，外部无法直接写入。此外，缓存数据来自RSS feed解析结果，SimplePie在保存前已将数据序列化为数组，不包含用户可控的序列化对象。因此，该反序列化点不可利用。
- src/wp-includes/SimplePie/Cache/File.php:126 使用unserialize，但数据源为本地缓存文件
- 缓存文件名由SimplePie内部生成（基于feed URL的哈希），不可由外部用户控制
- 缓存文件存储在wp-content/uploads/simplepie/目录下，该目录通常配置为不允许直接访问或写入
- save()方法写入的是SimplePie内部数据结构的序列化结果，而非用户原始输入
- WordPress核心中未发现与SimplePie缓存文件相关的文件上传或写入漏洞

Validation plan:

- 检查SimplePie缓存文件名生成逻辑：确认文件名是否包含用户可控参数
- 检查缓存文件存储目录的权限设置：确认是否允许外部写入
- 审查save()方法：确认写入内容是否包含用户可控的序列化对象
- 在测试环境中尝试通过正常RSS抓取流程触发反序列化，观察是否出现异常

Possible false-positive conditions:

- 缓存文件名不可预测且不可由用户指定
- 缓存文件内容由SimplePie内部生成，不包含外部输入
- WordPress已对上传目录进行权限控制，防止直接写入
- 未发现任何可导致攻击者控制缓存文件内容的代码路径
- 缓存文件名不可预测且不可由用户指定
- 缓存文件内容由SimplePie内部生成，不包含外部输入
- WordPress已对上传目录进行权限控制，防止直接写入
- 未发现任何可导致攻击者控制缓存文件内容的代码路径

### 3. 不安全反序列化可能触发代码执行

- Finding ID: `47246171d822`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/SimplePie/Cache/Memcache.php:131`
- Scanner: multi-scanner

```text
return unserialize($data);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/SimplePie/Cache/Memcache.php:131 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | multi-agent-llm-review-agent:fallback | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| 缺少类型校验或沙箱隔离 | Unknown | multi-agent-llm-review-agent:fallback | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/Memcache.php:131 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| multi-agent-llm-review-agent:fallback | propagation | Unknown | medium | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| multi-agent-llm-review-agent:fallback | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_multi_round | propagation | high | 0.33 → 0.33 | 0.0000 | 三轮 LLM 复核(auditor→critic→judge)验证传播路径 |
| 2 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 3 | llm_review | propagation | medium | 0.33 → 0.33 | 0.0000 | 单轮 LLM 复核验证传播路径 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:fallback
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string.
- Risk adjustment: 若验证发现 Memcache 仅监听本地且无可用 POP 链，严重性应从 Critical 降至 Medium 或 Low（仅限 DoS）；若确认 Memcache 暴露在不可信网络且存在可利用 POP 链，则维持 Critical。

Review evidence chain:

- 扫描器规则匹配到第131行使用了 unserialize() 函数处理变量 $data
- 追溯数据源发现 $data 来源于第127行 $this->cache->get($this->name)，即从 Memcache 中读取的缓存数据
- Memcache 默认未提供身份认证机制，若暴露在不可信网络中，缓存数据极易被篡改

Validation plan:

- 检查项目的配置文件（如 wp-config.php）中 Memcache 的连接地址，确认其是否绑定在 127.0.0.1 或内网地址，且端口是否对外网暴露
- 在测试环境中，向对应的 Memcache 实例中手动写入一段包含恶意序列化 Payload 的伪造数据（使用无害的 POP 链如仅触发 sleep 或写文件到 /tmp/ 目录），然后触发 SimplePie 的 load() 方法，观察反序列化是否成功执行
- 审计 WordPress 核心代码及插件，查找是否存在可被利用的 POP 链（魔术方法如 __destruct、__wakeup 中存在危险操作），以确认反序列化能否升级为 RCE

Possible false-positive conditions:

- Memcache 服务仅监听在本地回环地址（127.0.0.1）且无外部访问权限，攻击者无法篡改缓存内容
- WordPress 环境中不存在可利用的 POP 链，导致反序列化仅能造成异常或拒绝服务，无法实现代码执行
- Memcache 扩展配置了 sasl 认证且密码强度足够，未授权用户无法写入数据

### 4. 不安全反序列化可能触发代码执行

- Finding ID: `f1c7d4dac94e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/SimplePie/Cache/Memcached.php:122`
- Scanner: multi-scanner

```text
return unserialize($data);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/SimplePie/Cache/Memcached.php:122 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/Memcached.php:122 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |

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

- 扫描器 `multi-scanner` 在 `src/wp-includes/SimplePie/Cache/Memcached.php:122` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. 不安全反序列化可能触发代码执行

- Finding ID: `3de0a05db546`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/SimplePie/Cache/MySQL.php:318`
- Scanner: multi-scanner

```text
$data = unserialize($row[1]);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/SimplePie/Cache/MySQL.php:318 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/MySQL.php:318 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-502: The product deserializes untrusted data without sufficiently ensuring that the resulting data will be valid. Mitigations: If available, use the signing/sealing features of the programming language to |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |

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

- 扫描器 `multi-scanner` 在 `src/wp-includes/SimplePie/Cache/MySQL.php:318` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. 不安全反序列化可能触发代码执行

- Finding ID: `edb615116f60`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/SimplePie/Cache/MySQL.php:366`
- Scanner: multi-scanner

```text
$feed['child'][SIMPLEPIE_NAMESPACE_ATOM_10]['entry'][] = unserialize($row);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/SimplePie/Cache/MySQL.php:366 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/MySQL.php:366 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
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

- 扫描器 `multi-scanner` 在 `src/wp-includes/SimplePie/Cache/MySQL.php:366` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 7. 不安全反序列化可能触发代码执行

- Finding ID: `1a1fb30ce1a4`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/SimplePie/Cache/Redis.php:122`
- Scanner: multi-scanner

```text
return unserialize($data);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/SimplePie/Cache/Redis.php:122 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/Redis.php:122 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 8. 不安全反序列化可能触发代码执行

- Finding ID: `1c49b835adda`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/blocks/legacy-widget.php:40`
- Scanner: multi-scanner

```text
$instance = unserialize( $serialized_instance );
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/blocks/legacy-widget.php:40 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/blocks/legacy-widget.php:40 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. 不安全反序列化可能触发代码执行

- Finding ID: `3049dd292b9a`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/class-wp-customize-widgets.php:1474`
- Scanner: multi-scanner

```text
$instance = unserialize( $decoded );
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/class-wp-customize-widgets.php:1474 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/class-wp-customize-widgets.php:1474 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. 不安全反序列化可能触发代码执行

- Finding ID: `79a99f3eb25e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/functions.php:650`
- Scanner: multi-scanner

```text
return @unserialize( trim( $data ) );
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/functions.php:650 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/functions.php:650 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. 不安全反序列化可能触发代码执行

- Finding ID: `9708baf7ae50`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-widget-types-controller.php:487`
- Scanner: multi-scanner

```text
$instance = unserialize( $serialized_instance );
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/rest-api/endpoints/class-wp-rest-widget-types-controller.php:487 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-widget-types-controller.php:487 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. 不安全反序列化可能触发代码执行

- Finding ID: `d3d138505702`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-widgets-controller.php:584`
- Scanner: multi-scanner

```text
$instance = unserialize( $serialized_instance );
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/rest-api/endpoints/class-wp-rest-widgets-controller.php:584 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-widgets-controller.php:584 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. 不安全反序列化可能触发代码执行

- Finding ID: `83d9cf6437a2`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/wp-includes/rss.php:803`
- Scanner: multi-scanner

```text
return unserialize( $data );
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-includes/rss.php:803 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-includes/rss.php:803 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. 不安全反序列化可能触发代码执行

- Finding ID: `3754e835df4e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/js/_enqueues/lib/lists.js:209`
- Scanner: rule-based-scanner

```text
var url      = wpAjax.unserialize( element.attr( 'href' ) ),
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/lib/lists.js:209 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/lib/lists.js:209 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. 不安全反序列化可能触发代码执行

- Finding ID: `4f86fe51ed8c`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/js/_enqueues/lib/lists.js:337`
- Scanner: rule-based-scanner

```text
}, wpAjax.unserialize( data[4] || '' ) ) );
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/lib/lists.js:337 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/lib/lists.js:337 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. 不安全反序列化可能触发代码执行

- Finding ID: `69695396c76f`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/js/_enqueues/lib/lists.js:428`
- Scanner: rule-based-scanner

```text
}, wpAjax.unserialize( data[4] || '' ) );
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/lib/lists.js:428 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/lib/lists.js:428 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. 不安全反序列化可能触发代码执行

- Finding ID: `7361986a640e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/js/_enqueues/lib/lists.js:523`
- Scanner: rule-based-scanner

```text
}, wpAjax.unserialize( data[6] || '' ) );
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/lib/lists.js:523 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/lib/lists.js:523 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. 不安全反序列化可能触发代码执行

- Finding ID: `ad65c103bcd6`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/wp-includes/Requests/src/Utility/FilteredIterator.php:96`
- Scanner: rule-based-scanner

```text
public function unserialize($data) {}
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/Requests/src/Utility/FilteredIterator.php:96 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/Requests/src/Utility/FilteredIterator.php:96 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. 不安全反序列化可能触发代码执行

- Finding ID: `eb93cfa10bc6`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/wp-includes/rss.php:802`
- Scanner: rule-based-scanner

```text
function unserialize ( $data ) {
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/rss.php:802 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/rss.php:802 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `insecure-deserialization` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. Using variable interpolation `${{...}}` with `github` context data in a `actions/github-script`'s `script:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `50d932fd80d9`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/failed-workflow.yml:37`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-script-injection.github-script-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/failed-workflow.yml:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-script-injection.github-script-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/failed-workflow.yml:37 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-script-injection.github-script-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `7ccf94815b0a`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/install-testing.yml:76`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/install-testing.yml:76 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/install-testing.yml:76 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. This workflow uses `secrets: inherit` to pass all of the calling workflow's secrets to a reusable workflow. This violates the principle of least privilege because the called workflow receives access to every secret in the repository, not just the ones it needs. If the called workflow is compromised or sourced from a third party, an attacker gains access to all repository secrets. Instead, explicitly pass only the secrets that the called workflow requires using the `secrets:` map, e.g. `secrets: { MY_SECRET: ${{ secrets.MY_SECRET }} }`.

- Finding ID: `f5abcdc21e69`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/phpunit-tests.yml:42`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.secrets-inherit.secrets-inherit` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/phpunit-tests.yml:42 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.secrets-inherit.secrets-inherit` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/phpunit-tests.yml:42 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.secrets-inherit.secrets-inherit` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. This workflow uses `secrets: inherit` to pass all of the calling workflow's secrets to a reusable workflow. This violates the principle of least privilege because the called workflow receives access to every secret in the repository, not just the ones it needs. If the called workflow is compromised or sourced from a third party, an attacker gains access to all repository secrets. Instead, explicitly pass only the secrets that the called workflow requires using the `secrets:` map, e.g. `secrets: { MY_SECRET: ${{ secrets.MY_SECRET }} }`.

- Finding ID: `b67e2f0b5cea`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/phpunit-tests.yml:94`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.secrets-inherit.secrets-inherit` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/phpunit-tests.yml:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.secrets-inherit.secrets-inherit` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/phpunit-tests.yml:94 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.secrets-inherit.secrets-inherit` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. Using variable interpolation `${{...}}` with `github` context data in a `actions/github-script`'s `script:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `aa099dfd8a5a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/slack-notifications.yml:67`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-script-injection.github-script-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/slack-notifications.yml:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-script-injection.github-script-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/slack-notifications.yml:67 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-script-injection.github-script-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `bb0c11d29f63`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/slack-notifications.yml:149`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/slack-notifications.yml:149 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/slack-notifications.yml:149 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `7e2cda316284`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/slack-notifications.yml:158`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/slack-notifications.yml:158 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/slack-notifications.yml:158 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `4466a482be6d`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/upgrade-testing-run.yml:72`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/upgrade-testing-run.yml:72 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/upgrade-testing-run.yml:72 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `70fa56e5dc0c`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/upgrade-testing-run.yml:76`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/upgrade-testing-run.yml:76 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/upgrade-testing-run.yml:76 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `d8745f9fceda`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/upgrade-testing-run.yml:82`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/upgrade-testing-run.yml:82 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/upgrade-testing-run.yml:82 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `3bac1e1516b9`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/upgrade-testing-run.yml:88`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/upgrade-testing-run.yml:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/upgrade-testing-run.yml:88 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `cd2686e2ffb9`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/comment.php:284`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/comment.php:284 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/comment.php:284 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `9e7dad6d5766`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/comment.php:359`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/comment.php:359 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/comment.php:359 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `d3cb2753908e`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/edit-tags.php:112`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/edit-tags.php:112 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/edit-tags.php:112 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `70ac82405a72`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/edit-tags.php:168`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/edit-tags.php:168 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/edit-tags.php:168 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `9704b578b27d`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:732`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:732 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:732 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `e77859113c0e`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:791`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:791 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:791 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `7b159d949ec5`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:819`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:819 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:819 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `1a0dc328b725`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:845`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:845 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:845 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `0bbb66233fb1`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:2735`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:2735 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:2735 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `225ed8c95f0f`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:2765`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:2765 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:2765 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `8d9753b982cb`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:2870`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:2870 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:2870 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `44a844798fd2`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:2916`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:2916 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:2916 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `244f3e99f000`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:3110`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:3110 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:3110 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `69ea2375cdec`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:3202`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:3202 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:3202 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `eac761246b5a`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:3258`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:3258 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:3258 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `e62f5aacd66f`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:3967`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:3967 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:3967 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `4624e1f3a45f`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:4432`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. | semgrep: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-admin/includes/ajax-actions.php:4432 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. \| semgrep: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-admin/includes/ajax-actions.php:4432 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. \| semgrep: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `427f20927d0d`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:4728`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:4728 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:4728 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. 发现危险动态执行函数

- Finding ID: `96d62d433c60`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-debug-data.php:664`
- Scanner: rule-based-scanner

```text
$gs = exec( 'gs --version' );
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-wp-debug-data.php:664 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-wp-debug-data.php:664 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `1666199d8abb`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-list-table.php:734`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-list-table.php:734 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-list-table.php:734 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `98785aca5455`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/ms.php:939`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ms.php:939 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ms.php:939 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `08f86cf04888`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/link.php:85`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/link.php:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/link.php:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `c3f3cf6940e6`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/link.php:94`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/link.php:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/link.php:94 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `bccd48a4a4a9`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/network/site-settings.php:124`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/network/site-settings.php:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/network/site-settings.php:124 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `9f5620a7ed66`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/network/sites.php:166`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/network/sites.php:166 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/network/sites.php:166 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `54458a4e56cd`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/network/themes.php:93`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/network/themes.php:93 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/network/themes.php:93 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `a209d4c25daf`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/plugins.php:166`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugins.php:166 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugins.php:166 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `976fdf6f4196`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/plugins.php:377`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugins.php:377 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugins.php:377 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `6762b4ec15aa`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/post.php:211`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/post.php:211 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/post.php:211 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `837ee11a4cd5`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/post.php:225`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/post.php:225 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/post.php:225 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `2fa5584d567a`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/post.php:305`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/post.php:305 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/post.php:305 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `8e0417067c6b`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/post.php:334`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/post.php:334 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/post.php:334 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `5878a269fd16`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/setup-config.php:334`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/setup-config.php:334 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/setup-config.php:334 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `bdc84f5362dd`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/themes.php:57`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/themes.php:57 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/themes.php:57 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `80931153600f`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update-core.php:1198`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update-core.php:1198 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update-core.php:1198 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `e9322d33902c`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update-core.php:1239`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update-core.php:1239 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update-core.php:1239 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `cd00903c87fa`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update-core.php:1324`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update-core.php:1324 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update-core.php:1324 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `99f59c947a9d`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:44`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:44 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:44 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `5f08af256428`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:71`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:71 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:71 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `e28c14c9c229`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:85`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `7ad2d3372d86`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:87`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:87 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `d790d324dda2`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:137`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:137 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:137 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `85f6f3d43493`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:222`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:222 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:222 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `dfd5f99c70da`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:245`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:245 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:245 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `97370c022eac`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:289`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:289 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:289 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `48ea1a5216dc`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/update.php:362`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/update.php:362 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/update.php:362 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. PHP SQL 查询疑似拼接请求参数

- Finding ID: `8fb3c9a3c0ba`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/user-edit.php:165`
- Scanner: rule-based-scanner

```text
$wpdb->query( $wpdb->prepare( "UPDATE {$wpdb->signups} SET user_email = %s WHERE user_login = %s", $_POST['email'], $user_login ) );
```

Scanner evidence: 规则 `php-sql-request-concat` 命中了高风险代码模式。

Recommendation: 使用预编译语句和绑定参数，避免直接拼接请求参数。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/user-edit.php:165 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `php-sql-request-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/user-edit.php:165 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `php-sql-request-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `4bab5d5fe32e`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/users.php:186`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/users.php:186 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/users.php:186 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `3ab080dce51c`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/widgets-form.php:126`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/widgets-form.php:126 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/widgets-form.php:126 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `2a84dc2c9ca1`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/widgets-form.php:349`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/widgets-form.php:349 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/widgets-form.php:349 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. Backticks use may lead to command injection vulnerabilities.

- Finding ID: `a13f2f367413`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.lib.php:1787`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.lib.php:1787 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.lib.php:1787 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. Backticks use may lead to command injection vulnerabilities.

- Finding ID: `516fb1ea570b`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.php:488`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.php:488 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.php:488 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. Backticks use may lead to command injection vulnerabilities.

- Finding ID: `fef0928fc923`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.php:1807`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.php:1807 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.php:1807 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. Backticks use may lead to command injection vulnerabilities.

- Finding ID: `b7ca395ef4b1`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.php:1818`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.php:1818 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.php:1818 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.backticks-use.backticks-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues

- Finding ID: `1d9b18a45dd2`
- Category: CWE-697: Incorrect Comparison
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/ID3/module.audio-video.matroska.php:1390`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/module.audio-video.matroska.php:1390 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/module.audio-video.matroska.php:1390 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. Executing non-constant commands. This can lead to command injection.

- Finding ID: `734459eeb2ae`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/PHPMailer.php:1763`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/PHPMailer/PHPMailer.php:1763 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/PHPMailer/PHPMailer.php:1763 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. Executing non-constant commands. This can lead to command injection.

- Finding ID: `81e83c0a2144`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/PHPMailer.php:1789`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/PHPMailer/PHPMailer.php:1789 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/PHPMailer/PHPMailer.php:1789 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. 发现危险动态执行函数

- Finding ID: `c4b658920917`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Cache/MySQL.php:131`
- Scanner: rule-based-scanner

```text
$query = $this->mysql->exec('CREATE TABLE `' . $this->options['extras']['prefix'] . 'cache_data` (`id` TEXT CHARACTER SET utf8 NOT NULL, `items` SMALLINT NOT NULL DEFAULT 0, `data` BLOB NOT NULL, `mtime` INT UNSIGNED NOT NULL, UNIQUE (`id`(125)))');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Cache/MySQL.php:131 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/MySQL.php:131 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. 发现危险动态执行函数

- Finding ID: `dc3e839e92f8`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Cache/MySQL.php:142`
- Scanner: rule-based-scanner

```text
$query = $this->mysql->exec('CREATE TABLE `' . $this->options['extras']['prefix'] . 'items` (`feed_id` TEXT CHARACTER SET utf8 NOT NULL, `id` TEXT CHARACTER SET utf8 NOT NULL, `data` MEDIUMBLOB NOT NULL, `posted` INT UNSIGNED NOT NULL, INDEX `feed_id` (`feed_id`(125)))');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Cache/MySQL.php:142 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/MySQL.php:142 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. Executing non-constant commands. This can lead to command injection.

- Finding ID: `a8b44084b757`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/Text/Diff/Engine/shell.php:50`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/Text/Diff/Engine/shell.php:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/Text/Diff/Engine/shell.php:50 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. Executing non-constant commands. This can lead to command injection.

- Finding ID: `22c3c607434b`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/class-snoopy.php:1018`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/class-snoopy.php:1018 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/class-snoopy.php:1018 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. 发现危险动态执行函数

- Finding ID: `1d282c38570c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/class-snoopy.php:1018`
- Scanner: rule-based-scanner

```text
exec( $this->curl_path . ' ' . $cmdline_params . ' ' . escapeshellarg( $URI ), $results, $return );
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-snoopy.php:1018 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-snoopy.php:1018 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues

- Finding ID: `9c39fff02b3f`
- Category: CWE-697: Incorrect Comparison
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/class-wp-query.php:1905`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/class-wp-query.php:1905 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/class-wp-query.php:1905 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 94. Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues

- Finding ID: `79f76c93c5ef`
- Category: CWE-697: Incorrect Comparison
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2145`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/general-template.php:2145 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/general-template.php:2145 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 95. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `44d9f6cc31a5`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2283`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/general-template.php:2283 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/general-template.php:2283 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 96. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `b93c3e4fe18b`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2301`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/general-template.php:2301 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/general-template.php:2301 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 97. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `25b79ffc8bc0`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2309`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/general-template.php:2309 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/general-template.php:2309 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 98. User data flows into this manually-constructed SQL string. User data can be safely inserted into SQL strings using prepared statements or an object-relational mapper (ORM). Manually-constructed SQL strings is a possible indicator of SQL injection, which could let an attacker steal or manipulate data from the database. Instead, use prepared statements (`$mysqli->prepare("INSERT INTO test(id, label) VALUES (?, ?)");`) or a safe library.

- Finding ID: `23d10c4c6094`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2350`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/general-template.php:2350 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/general-template.php:2350 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-sql-string.tainted-sql-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 99. Make sure comparisons involving md5 values are strict (use `===` not `==`) to avoid type juggling issues

- Finding ID: `41f5304761e2`
- Category: CWE-697: Incorrect Comparison
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:344`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-functions.php:344 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-functions.php:344 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.md5-loose-equality.md5-loose-equality` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 100. Detected calls to child_process from a function argument `cmd`. This could lead to a command injection if the input is user controllable. Try to avoid calls to child_process, and if it is needed ensure user input is correctly sanitized or sandboxed. 

- Finding ID: `275ae3b768ba`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `tools/local-env/scripts/install.js:49`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.detect-child-process.detect-child-process` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | tools/local-env/scripts/install.js:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.detect-child-process.detect-child-process` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | tools/local-env/scripts/install.js:49 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.detect-child-process.detect-child-process` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 101. Detected calls to child_process from a function argument `info`. This could lead to a command injection if the input is user controllable. Try to avoid calls to child_process, and if it is needed ensure user input is correctly sanitized or sandboxed. 

- Finding ID: `87f28f3e52ae`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `tools/local-env/scripts/start.js:44`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.detect-child-process.detect-child-process` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | tools/local-env/scripts/start.js:44 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.detect-child-process.detect-child-process` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | tools/local-env/scripts/start.js:44 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.detect-child-process.detect-child-process` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 102. 文件上传可能缺少类型和大小校验

- Finding ID: `9278988482d0`
- Category: File Upload
- Severity: High
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-background.php:536`
- Scanner: rule-based-scanner

```text
$uploaded_file = $_FILES['import'];
```

Scanner evidence: 规则 `file-upload-no-validation` 命中了高风险代码模式。

Recommendation: 校验文件类型（白名单扩展名+MIME）、限制大小、存储到非 Web 可达目录。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-background.php:536 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `file-upload-no-validation` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-background.php:536 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `file-upload-no-validation` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 103. 文件上传可能缺少类型和大小校验

- Finding ID: `369f21ceac9b`
- Category: File Upload
- Severity: High
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-image-header.php:974`
- Scanner: rule-based-scanner

```text
$uploaded_file = $_FILES['import'];
```

Scanner evidence: 规则 `file-upload-no-validation` 命中了高风险代码模式。

Recommendation: 校验文件类型（白名单扩展名+MIME）、限制大小、存储到非 Web 可达目录。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-image-header.php:974 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `file-upload-no-validation` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:974 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `file-upload-no-validation` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 104. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `4160d7eca2af`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:87`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:87 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 105. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `cd78fdb25b75`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:89`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:89 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:89 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 106. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `517c4b7ea223`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:119`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:119 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:119 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 107. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `994ebe303c37`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:122`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:122 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:122 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 108. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `30fd97182195`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:212`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:212 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:212 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 109. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `af329fe1916e`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:230`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:230 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:230 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 110. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `45b9ae3fbf2f`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:248`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:248 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:248 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 111. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `27e89c5e688c`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:285`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:285 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:285 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 112. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `a34321bd327f`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:288`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:288 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:288 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 113. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `cffe256d1142`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:379`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:379 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:379 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 114. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `9226adff03f0`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:400`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:400 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:400 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 115. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `548b872f80f6`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:404`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:404 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:404 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 116. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `335f8bebf3a4`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:415`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:415 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:415 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 117. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `8c54ba5d9516`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:438`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:438 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:438 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 118. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `cd8b689a6cf0`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:469`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:469 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:469 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 119. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `8d3152ad039e`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:472`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:472 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:472 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 120. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `0009bb66f616`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:524`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:524 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:524 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 121. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `103ae440d5f9`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:536`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:536 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:536 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 122. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `6d32377c4f83`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:628`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:628 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:628 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 123. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `a074bd1c73b3`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:764`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:764 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:764 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 124. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `fa968d2f1264`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:770`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:770 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:770 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 125. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `0d299fa39cae`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:772`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:772 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:772 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 126. FTP allows for unencrypted file transfers. Consider using an encrypted alternative.

- Finding ID: `0813feb24861`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:827`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:827 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:827 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.ftp-use.ftp-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 127. SSL verification is disabled but should not be (currently CURLOPT_SSL_VERIFYPEER= 0)

- Finding ID: `b1285629e27e`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/Requests/src/Transport/Curl.php:194`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.curl-ssl-verifypeer-off.curl-ssl-verifypeer-off` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/Requests/src/Transport/Curl.php:194 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.curl-ssl-verifypeer-off.curl-ssl-verifypeer-off` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/Requests/src/Transport/Curl.php:194 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.curl-ssl-verifypeer-off.curl-ssl-verifypeer-off` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 128. The 'phpinfo' function may reveal sensitive information about your environment.

- Finding ID: `d0b07db8d406`
- Category: CWE-200: Exposure of Sensitive Information to an Unauthorized Actor
- Severity: High
- Confidence: Medium
- Location: `src/wp-includes/functions.php:6081`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.phpinfo-use.phpinfo-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/functions.php:6081 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.phpinfo-use.phpinfo-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/functions.php:6081 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.phpinfo-use.phpinfo-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 129. Service 'app' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this.

- Finding ID: `51c4e4d2b32d`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `.devcontainer/docker-compose.yml:4`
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
| 定位到具体文件与代码行 | Supported | multi-scanner | .devcontainer/docker-compose.yml:4 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | .devcontainer/docker-compose.yml:4 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 130. Service 'db' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this.

- Finding ID: `a2f1ff101d41`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `.devcontainer/docker-compose.yml:17`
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
| 定位到具体文件与代码行 | Supported | multi-scanner | .devcontainer/docker-compose.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | .devcontainer/docker-compose.yml:17 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 131. This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown

- Finding ID: `08794aa3738f`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `.github/dependabot.yml:6`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/dependabot.yml:6 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/dependabot.yml:6 |
| semgrep | risky_sink | Supported | low | Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 132. This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/

- Finding ID: `17922a488e75`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `.npmrc:1`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .npmrc:1 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .npmrc:1 |
| semgrep | risky_sink | Supported | low | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 133. Service 'wordpress-develop' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this.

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

### 134. Service 'php' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `51d88cf57f91`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:36`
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
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:36 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 135. Service 'mysql' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this.

- Finding ID: `4ad6c8587e41`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:67`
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
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:67 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 136. Service 'cli' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `35445bb76bfe`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:95`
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
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:95 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:95 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 137. Service 'memcached' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `6eb13cea2006`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:125`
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
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:125 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | docker-compose.yml:125 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 138. 安全场景使用不安全随机数生成器

- Finding ID: `6933e5d23eb0`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/admin/postbox.js:390`
- Scanner: rule-based-scanner

```text
return 'sort_' + parseInt( Math.random() * 100000, 10 ).toString() + '_' + currentName;
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/admin/postbox.js:390 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/admin/postbox.js:390 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 139. The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message.

- Finding ID: `56f653502aef`
- Category: CWE-345: Insufficient Verification of Data Authenticity
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/lib/embed-template.js:14`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/js/_enqueues/lib/embed-template.js:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/js/_enqueues/lib/embed-template.js:14 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 140. 安全场景使用不安全随机数生成器

- Finding ID: `2923034a01ce`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/lib/image-edit.js:563`
- Scanner: rule-based-scanner

```text
'rand': t.intval(Math.random() * 1000000)
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/lib/image-edit.js:563 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/lib/image-edit.js:563 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 141. 安全场景使用不安全随机数生成器

- Finding ID: `898f730e61f0`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/wp/autosave.js:205`
- Scanner: rule-based-scanner

```text
var test = Math.random().toString(),
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/wp/autosave.js:205 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/wp/autosave.js:205 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 142. 安全场景使用不安全随机数生成器

- Finding ID: `eb7754e7f4d6`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/wp/customize/nav-menus.js:50`
- Scanner: rule-based-scanner

```text
return -Math.ceil( api.Menus.data.phpIntMax * Math.random() );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/wp/customize/nav-menus.js:50 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/wp/customize/nav-menus.js:50 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 143. 安全场景使用不安全随机数生成器

- Finding ID: `b6cb367e2c61`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/wp/editor/base.js:681`
- Scanner: rule-based-scanner

```text
var selectionID = 'SELRES_' + Math.random();
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/wp/editor/base.js:681 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/wp/editor/base.js:681 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 144. 安全场景使用不安全随机数生成器

- Finding ID: `077c2c7dd8eb`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/wp/embed.js:99`
- Scanner: rule-based-scanner

```text
secret = Math.random().toString( 36 ).substring( 2, 12 );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/js/_enqueues/wp/embed.js:99 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/js/_enqueues/wp/embed.js:99 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 145. The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message.

- Finding ID: `eb2b9a2090ed`
- Category: CWE-345: Insufficient Verification of Data Authenticity
- Severity: Medium
- Confidence: Medium
- Location: `src/js/_enqueues/wp/embed.js:109`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/js/_enqueues/wp/embed.js:109 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/js/_enqueues/wp/embed.js:109 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 146. 安全场景使用不安全随机数生成器

- Finding ID: `41dd09ef78f1`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/admin.php:80`
- Scanner: rule-based-scanner

```text
if ( $c <= 50 || ( $c > 50 && mt_rand( 0, (int) ( $c / 50 ) ) === 1 ) ) {
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/admin.php:80 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/admin.php:80 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 147. File name based on user input risks server-side request forgery.

- Finding ID: `9655887839ff`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/admin.php:265`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. | semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-admin/admin.php:265 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | multi-scanner | semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. \| semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-admin/admin.php:265 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. \| semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 148. File name based on user input risks server-side request forgery.

- Finding ID: `2e48b7657932`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/admin.php:266`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. | semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/wp-admin/admin.php:266 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | multi-scanner | semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. \| semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | src/wp-admin/admin.php:266 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. \| semgrep: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 149. File name based on user input risks server-side request forgery.

- Finding ID: `e35d1c34b91d`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/admin.php:290`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/admin.php:290 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/admin.php:290 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 150. Callable based on user input risks remote code execution.

- Finding ID: `2746460a25eb`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/admin.php:364`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/admin.php:364 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/admin.php:364 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 151. 安全场景使用不安全随机数生成器

- Finding ID: `82bfabeb596a`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:516`
- Scanner: rule-based-scanner

```text
if ( 0 == $total % $per_page || 1 == mt_rand( 1, $per_page ) ) {
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/ajax-actions.php:516 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/ajax-actions.php:516 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 152. <- A new object is created where the class name is based on user input. This could lead to remote code execution, as it allows to instantiate any class in the application.

- Finding ID: `3acd991504e5`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:1594`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-object-instantiation.tainted-object-instantiation` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:1594 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-object-instantiation.tainted-object-instantiation` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:1594 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-object-instantiation.tainted-object-instantiation` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 153. Callable based on user input risks remote code execution.

- Finding ID: `cde7e598d748`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:5020`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:5020 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:5020 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 154. Callable based on user input risks remote code execution.

- Finding ID: `499618cc1cd5`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/ajax-actions.php:5210`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/ajax-actions.php:5210 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/ajax-actions.php:5210 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 155. File name based on user input risks server-side request forgery.

- Finding ID: `cdb8617ac070`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-custom-image-header.php:849`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-custom-image-header.php:849 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:849 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 156. File name based on user input risks server-side request forgery.

- Finding ID: `ece72753dff9`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-custom-image-header.php:878`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-custom-image-header.php:878 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:878 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 157. File name based on user input risks server-side request forgery.

- Finding ID: `a39fea4d0d74`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-custom-image-header.php:1092`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-custom-image-header.php:1092 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:1092 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 158. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `542807828d0d`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-file-upload-upgrader.php:129`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-file-upload-upgrader.php:129 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-file-upload-upgrader.php:129 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 159. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `d4ac9e79d411`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:2243`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:2243 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:2243 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 160. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `ab91634adbe6`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:2271`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:2271 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:2271 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 161. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `8baa7b70a8e8`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:2326`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:2326 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:2326 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 162. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `669dce29486f`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:2903`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:2903 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:2903 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 163. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `9aaaef4b577d`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4040`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4040 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4040 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 164. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `f448d84d2336`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4880`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4880 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4880 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 165. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `ce0f0f67456b`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4895`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4895 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4895 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 166. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `da2cdc1e7936`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4913`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4913 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4913 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 167. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `8dbe3f52b7a2`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4924`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4924 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4924 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 168. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `7e2c170b638c`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4940`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4940 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4940 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 169. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `ec3985ac8de6`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4966`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4966 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4966 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 170. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `25401447307f`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:4978`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:4978 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:4978 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 171. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `72509f639430`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:5242`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:5242 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:5242 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 172. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `54fac591864b`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-pclzip.php:5665`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-pclzip.php:5665 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-pclzip.php:5665 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 173. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `3dae90f7aa1c`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-direct.php:382`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-direct.php:382 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-direct.php:382 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 174. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `2067a162a676`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:142`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:142 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:142 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 175. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `c95ee9786eff`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:148`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:148 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:148 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 176. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `1faddc10468a`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:160`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:160 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:160 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 177. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `8ec7dc58f63d`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:193`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:193 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:193 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 178. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `80276aec2501`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:206`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:206 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:206 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 179. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `555779e29b90`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpext.php:215`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpext.php:215 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpext.php:215 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 180. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `d04649a61441`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:146`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:146 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:146 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 181. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `16440ea33ff0`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:154`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:154 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:154 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 182. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `698f18ebd9da`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:171`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:171 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:171 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 183. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `b9cc3df035e4`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:204`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:204 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:204 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 184. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `c22cc1492116`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:215`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:215 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:215 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 185. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `16d7424e4dd0`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:229`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:229 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-filesystem-ftpsockets.php:229 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 186. Callable based on user input risks remote code execution.

- Finding ID: `e298a3203c8d`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-list-table.php:734`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-list-table.php:734 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-list-table.php:734 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 187. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `481b4852dc62`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-upgrader.php:386`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/class-wp-upgrader.php:386 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/class-wp-upgrader.php:386 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 188. 安全场景使用不安全随机数生成器

- Finding ID: `753f1e91cb17`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:338`
- Scanner: rule-based-scanner

```text
<# var elementId = 'el-' + String( Math.random() ); #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/file.php:338 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/file.php:338 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 189. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `83791c035163`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:1019`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:1019 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:1019 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 190. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `897145f4f569`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:1182`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:1182 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:1182 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 191. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `eefea5641f4a`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:1212`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:1212 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:1212 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 192. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `981e143da368`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:1239`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:1239 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:1239 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 193. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `e1976fe25203`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:1250`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:1250 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:1250 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 194. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `ce40b184a988`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:1330`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:1330 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:1330 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 195. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `ff4bc61a51aa`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:2283`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/file.php:2283 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/file.php:2283 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 196. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `521fd881f1c8`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/media.php:1062`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/media.php:1062 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/media.php:1062 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 197. 安全场景使用不安全随机数生成器

- Finding ID: `0a6e8663230d`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/ms.php:745`
- Scanner: rule-based-scanner

```text
$post_name .= mt_rand( 1, 10 );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/ms.php:745 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/ms.php:745 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 198. Callable based on user input risks remote code execution.

- Finding ID: `22f0e945f9c8`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/post.php:444`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/post.php:444 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/post.php:444 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 199. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `3675604265a6`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/privacy-tools.php:570`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/privacy-tools.php:570 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/privacy-tools.php:570 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 200. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `d08c77abc114`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/privacy-tools.php:573`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/includes/privacy-tools.php:573 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/includes/privacy-tools.php:573 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 201. Callable based on user input risks remote code execution.

- Finding ID: `569c39e939f6`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/network/site-settings.php:128`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/network/site-settings.php:128 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/network/site-settings.php:128 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 202. File name based on user input risks server-side request forgery.

- Finding ID: `7dda402b0211`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/plugin-editor.php:117`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugin-editor.php:117 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugin-editor.php:117 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 203. File name based on user input risks server-side request forgery.

- Finding ID: `1738b3c7fa4f`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/plugin-editor.php:170`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugin-editor.php:170 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugin-editor.php:170 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 204. File name based on user input risks server-side request forgery.

- Finding ID: `c4299c6e07c2`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/plugin-editor.php:222`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugin-editor.php:222 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugin-editor.php:222 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 205. File name based on user input risks server-side request forgery.

- Finding ID: `112c62cea149`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/plugin-editor.php:230`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugin-editor.php:230 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugin-editor.php:230 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 206. File name based on user input risks server-side request forgery.

- Finding ID: `2f36c4bb0d23`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/plugin-editor.php:302`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/plugin-editor.php:302 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/plugin-editor.php:302 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 207. Callable based on user input risks remote code execution.

- Finding ID: `a0e9dc7fb6f9`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/widgets-form.php:291`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-admin/widgets-form.php:291 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-admin/widgets-form.php:291 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-callable.tainted-callable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 208. 安全场景使用不安全随机数生成器

- Finding ID: `c638e2e84433`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-content/plugins/hello.php:49`
- Scanner: rule-based-scanner

```text
return wptexturize( $lyrics[ mt_rand( 0, count( $lyrics ) - 1 ) ] );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-content/plugins/hello.php:49 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-content/plugins/hello.php:49 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 209. This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/

- Finding ID: `e62896e79fb8`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-content/themes/twentytwenty/.npmrc:1`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-content/themes/twentytwenty/.npmrc:1 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-content/themes/twentytwenty/.npmrc:1 |
| semgrep | risky_sink | Supported | low | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 210. This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/

- Finding ID: `fb23bb27302a`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-content/themes/twentytwentyone/.npmrc:1`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-content/themes/twentytwentyone/.npmrc:1 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-content/themes/twentytwentyone/.npmrc:1 |
| semgrep | risky_sink | Supported | low | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 211. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `654195df0c04`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.lib.php:1530`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.lib.php:1530 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.lib.php:1530 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 212. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `972865f8a059`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.php:1842`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.php:1842 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.php:1842 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 213. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `033dbeedf2ac`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.php:1843`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.php:1843 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.php:1843 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 214. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `eae77d1ca28b`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/getid3.php:2458`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/getid3.php:2458 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/getid3.php:2458 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 215. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `128e528d8ca3`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/module.audio-video.riff.php:1980`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ID3/module.audio-video.riff.php:1980 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ID3/module.audio-video.riff.php:1980 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 216. 安全场景使用不安全随机数生成器

- Finding ID: `fc8fb2dfe20f`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/PHPMailer.php:2796`
- Scanner: rule-based-scanner

```text
$bytes = hash('sha256', uniqid((string) mt_rand(), true), true);
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/PHPMailer/PHPMailer.php:2796 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/PHPMailer/PHPMailer.php:2796 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 217. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `cf28f428e862`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/PHPMailer.php:3064`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/PHPMailer/PHPMailer.php:3064 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/PHPMailer/PHPMailer.php:3064 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 218. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `30872037c914`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/PHPMailer.php:3067`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/PHPMailer/PHPMailer.php:3067 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/PHPMailer/PHPMailer.php:3067 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 219. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `382c9b25ce7a`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/PHPMailer.php:3073`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/PHPMailer/PHPMailer.php:3073 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/PHPMailer/PHPMailer.php:3073 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 220. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `f20bf0169849`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Cache/File.php:160`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/SimplePie/Cache/File.php:160 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/SimplePie/Cache/File.php:160 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 221. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `1240a80e64f0`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/Text/Diff/Engine/shell.php:51`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/Text/Diff/Engine/shell.php:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/Text/Diff/Engine/shell.php:51 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 222. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `11003a9135c8`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/Text/Diff/Engine/shell.php:52`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/Text/Diff/Engine/shell.php:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/Text/Diff/Engine/shell.php:52 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 223. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `8e1a7eee7e34`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-snoopy.php:1084`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/class-snoopy.php:1084 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/class-snoopy.php:1084 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 224. 安全场景使用不安全随机数生成器

- Finding ID: `148f671ab983`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-customize-manager.php:4338`
- Scanner: rule-based-scanner

```text
<# var elementId = 'el-' + String( Math.random() ); #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-customize-manager.php:4338 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-customize-manager.php:4338 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 225. 安全场景使用不安全随机数生成器

- Finding ID: `3c847415fd4e`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/customize/class-wp-customize-code-editor-control.php:94`
- Scanner: rule-based-scanner

```text
<# var elementIdPrefix = 'el' + String( Math.random() ); #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/customize/class-wp-customize-code-editor-control.php:94 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/customize/class-wp-customize-code-editor-control.php:94 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 226. 安全场景使用不安全随机数生成器

- Finding ID: `ca6776c2c210`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:2284`
- Scanner: rule-based-scanner

```text
return win_is_writable( $path . uniqid( mt_rand() ) . '.tmp' );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:2284 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:2284 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 227. 安全场景使用不安全随机数生成器

- Finding ID: `80db8f1a4b4a`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:2287`
- Scanner: rule-based-scanner

```text
return win_is_writable( $path . '/' . uniqid( mt_rand() ) . '.tmp' );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:2287 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:2287 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 228. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `ef8190a1beac`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:2300`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/functions.php:2300 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/functions.php:2300 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 229. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `3ed46dcd590f`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7548`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/functions.php:7548 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/functions.php:7548 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 230. 安全场景使用不安全随机数生成器

- Finding ID: `df60185bfc85`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7775`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0xffff ),
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7775 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7775 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 231. 安全场景使用不安全随机数生成器

- Finding ID: `57542d26c3a6`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7776`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0xffff ),
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7776 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7776 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 232. 安全场景使用不安全随机数生成器

- Finding ID: `4af1ebcfba5d`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7777`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0xffff ),
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7777 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7777 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 233. 安全场景使用不安全随机数生成器

- Finding ID: `0540a94e4c63`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7778`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0x0fff ) | 0x4000,
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7778 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7778 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 234. 安全场景使用不安全随机数生成器

- Finding ID: `992c316cbc3d`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7779`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0x3fff ) | 0x8000,
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7779 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7779 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 235. 安全场景使用不安全随机数生成器

- Finding ID: `5ba207995418`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7780`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0xffff ),
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7780 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7780 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 236. 安全场景使用不安全随机数生成器

- Finding ID: `57e5fed09e80`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7781`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0xffff ),
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7781 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7781 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 237. 安全场景使用不安全随机数生成器

- Finding ID: `6a94ba7fc36e`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:7782`
- Scanner: rule-based-scanner

```text
mt_rand( 0, 0xffff )
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/functions.php:7782 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/functions.php:7782 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 238. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `41351c7b6b9b`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/functions.php:8237`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/functions.php:8237 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/functions.php:8237 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 239. 重定向 URL 可能由外部输入控制

- Finding ID: `370b72c7db5c`
- Category: Open Redirect
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-deprecated.php:295`
- Scanner: rule-based-scanner

```text
if ( isset( $_GET['redirect'] ) && isset( $_POST['redirect'] ) && $_GET['redirect'] !== $_POST['redirect'] ) {
```

Scanner evidence: 规则 `open-redirect` 命中了高风险代码模式。

Recommendation: 校验重定向目标为白名单域名或相对路径，拒绝外部 URL。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 重定向目标来自外部输入; 缺少目标白名单校验; 验证重定向是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-deprecated.php:295 |
| 存在重定向函数调用 | Supported | rule-based-scanner | 规则 `open-redirect` 命中了高风险代码模式。 |
| 重定向目标来自外部输入 | Unknown | - | - |
| 缺少目标白名单校验 | Unknown | - | - |
| 验证重定向是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-deprecated.php:295 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `open-redirect` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 240. File name based on user input risks server-side request forgery.

- Finding ID: `98521e328bf8`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-files.php:27`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-files.php:27 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-files.php:27 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 241. File name based on user input risks server-side request forgery.

- Finding ID: `ee71e8e176f1`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-files.php:34`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-files.php:34 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-files.php:34 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 242. File name based on user input risks server-side request forgery.

- Finding ID: `a1b05625b20c`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-files.php:45`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-files.php:45 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-files.php:45 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 243. File name based on user input risks server-side request forgery.

- Finding ID: `4149906af53e`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-files.php:57`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-files.php:57 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-files.php:57 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 244. File name based on user input risks server-side request forgery.

- Finding ID: `8240823210b7`
- Category: CWE-918: Server-Side Request Forgery (SSRF)
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-files.php:92`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: URL 来源可由外部输入控制; Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-files.php:92 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | semgrep | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |
| URL 来源可由外部输入控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-files.php:92 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.injection.tainted-filename.tainted-filename` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 245. 安全场景使用不安全随机数生成器

- Finding ID: `6f8ef90bfaa1`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:2109`
- Scanner: rule-based-scanner

```text
$id = mt_rand();
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:2109 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:2109 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 246. 安全场景使用不安全随机数生成器

- Finding ID: `c66a425e27ce`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:2731`
- Scanner: rule-based-scanner

```text
$hash            = md5( $value . time() . mt_rand() );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:2731 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:2731 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 247. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `8041bdddfeda`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-site.php:873`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/ms-site.php:873 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/ms-site.php:873 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 248. 安全场景使用不安全随机数生成器

- Finding ID: `283141e1980e`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/pluggable.php:2726`
- Scanner: rule-based-scanner

```text
$rnd_value  = md5( uniqid( microtime() . mt_rand(), true ) . $seed );
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/pluggable.php:2726 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/pluggable.php:2726 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 249. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `03427dbc2f6f`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php:1075`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php:1075 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php:1075 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 250. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `865b797d8086`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-edit-site-export-controller.php:91`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/rest-api/endpoints/class-wp-rest-edit-site-export-controller.php:91 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-edit-site-export-controller.php:91 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 251. The function `openssl_decrypt` returns either a string of the decrypted data on success or `false` on failure. If the failure case is not handled, this could lead to undefined behavior in your application. Please handle the case where `openssl_decrypt` returns `false`.

- Finding ID: `8027283a35bb`
- Category: CWE-252: Unchecked Return Value
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/sodium_compat/src/Compat.php:382`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.audit.openssl-decrypt-validate.openssl-decrypt-validate` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/wp-includes/sodium_compat/src/Compat.php:382 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.audit.openssl-decrypt-validate.openssl-decrypt-validate` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/wp-includes/sodium_compat/src/Compat.php:382 |
| semgrep | risky_sink | Supported | low | Semgrep rule `php.lang.security.audit.openssl-decrypt-validate.openssl-decrypt-validate` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 252. 安全场景使用不安全随机数生成器

- Finding ID: `9849a5a5d008`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/widgets/class-wp-widget-custom-html.php:268`
- Scanner: rule-based-scanner

```text
<# var elementIdPrefix = 'el' + String( Math.random() ).replace( /\D/g, '' ) + '_' #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/widgets/class-wp-widget-custom-html.php:268 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/widgets/class-wp-widget-custom-html.php:268 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 253. 安全场景使用不安全随机数生成器

- Finding ID: `a4e15b9fe867`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/widgets/class-wp-widget-media-image.php:355`
- Scanner: rule-based-scanner

```text
<# var elementIdPrefix = 'el' + String( Math.random() ) + '_'; #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/widgets/class-wp-widget-media-image.php:355 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/widgets/class-wp-widget-media-image.php:355 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 254. 安全场景使用不安全随机数生成器

- Finding ID: `8203f0387c67`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/widgets/class-wp-widget-media.php:419`
- Scanner: rule-based-scanner

```text
<# var elementIdPrefix = 'el' + String( Math.random() ) + '_' #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/widgets/class-wp-widget-media.php:419 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/widgets/class-wp-widget-media.php:419 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 255. 安全场景使用不安全随机数生成器

- Finding ID: `b9788774a9f4`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/widgets/class-wp-widget-text.php:534`
- Scanner: rule-based-scanner

```text
<# var elementIdPrefix = 'el' + String( Math.random() ).replace( /\D/g, '' ) + '_' #>
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/widgets/class-wp-widget-text.php:534 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/widgets/class-wp-widget-text.php:534 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 256. Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first.

- Finding ID: `0eb0cbc2a4fe`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `tools/release/sync-stable-blocks.js:101`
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
| 定位到具体文件与代码行 | Supported | semgrep | tools/release/sync-stable-blocks.js:101 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | tools/release/sync-stable-blocks.js:101 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 257. Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first.

- Finding ID: `638fd6f6815d`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `tools/release/sync-stable-blocks.js:121`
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
| 定位到具体文件与代码行 | Supported | semgrep | tools/release/sync-stable-blocks.js:121 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | tools/release/sync-stable-blocks.js:121 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 258. Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first.

- Finding ID: `3130196a5c33`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `tools/webpack/development.js:24`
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
| 定位到具体文件与代码行 | Supported | semgrep | tools/webpack/development.js:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | tools/webpack/development.js:24 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 259. 表单提交可能缺少 CSRF 保护

- Finding ID: `4edcaa6f5234`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-activate.php:131`
- Scanner: rule-based-scanner

```text
<form name="activateform" id="activateform" method="post" action="<?php echo network_site_url( $blog_details->path . 'wp-activate.php' ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-activate.php:131 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-activate.php:131 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 260. 表单提交可能缺少 CSRF 保护

- Finding ID: `2bf417f2fd73`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/edit-form-comment.php:19`
- Scanner: rule-based-scanner

```text
<form name="post" action="comment.php" method="post" id="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/edit-form-comment.php:19 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/edit-form-comment.php:19 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 261. 表单提交可能缺少 CSRF 保护

- Finding ID: `2e5c3ce1cac8`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/edit-tags.php:614`
- Scanner: rule-based-scanner

```text
<form id="posts-filter" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/edit-tags.php:614 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/edit-tags.php:614 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 262. 表单提交可能缺少 CSRF 保护

- Finding ID: `5389f1ccd225`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/erase-personal-data.php:156`
- Scanner: rule-based-scanner

```text
<form method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 操作改变服务器状态; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/erase-personal-data.php:156 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/erase-personal-data.php:156 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 263. 表单提交可能缺少 CSRF 保护

- Finding ID: `22a1da91aec2`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/export-personal-data.php:156`
- Scanner: rule-based-scanner

```text
<form method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 操作改变服务器状态; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/export-personal-data.php:156 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Supported | recon-agent | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/export-personal-data.php:156 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| recon-agent | controllable_source | Supported | low | 仓库解析发现同文件内存在 Web/CLI/请求入口点。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 264. 表单提交可能缺少 CSRF 保护

- Finding ID: `52cba0cd655e`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-background.php:322`
- Scanner: rule-based-scanner

```text
<form method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-background.php:322 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-background.php:322 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 265. 表单提交可能缺少 CSRF 保护

- Finding ID: `72edc30f257d`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-background.php:336`
- Scanner: rule-based-scanner

```text
<form method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-background.php:336 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-background.php:336 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 266. 表单提交可能缺少 CSRF 保护

- Finding ID: `72a48446b76a`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-background.php:348`
- Scanner: rule-based-scanner

```text
<td><form enctype="multipart/form-data" id="upload-form" class="wp-upload-form" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-background.php:348 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-background.php:348 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 267. 表单提交可能缺少 CSRF 保护

- Finding ID: `69f85a104792`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-background.php:370`
- Scanner: rule-based-scanner

```text
<form method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-background.php:370 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-background.php:370 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 268. 表单提交可能缺少 CSRF 保护

- Finding ID: `39a1ae9d44a9`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-image-header.php:659`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" id="upload-form" class="wp-upload-form" method="post" action="<?php echo esc_url( add_query_arg( 'step', 2 ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-image-header.php:659 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:659 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 269. 表单提交可能缺少 CSRF 保护

- Finding ID: `a2076407fcb7`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-image-header.php:691`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( add_query_arg( 'step', 1 ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-image-header.php:691 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:691 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 270. 表单提交可能缺少 CSRF 保护

- Finding ID: `65822b7c56fb`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-custom-image-header.php:930`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( add_query_arg( 'step', 3 ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-custom-image-header.php:930 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-custom-image-header.php:930 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 271. 使用弱加密算法或不安全哈希

- Finding ID: `5fe3d1380475`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-community-events.php:316`
- Scanner: rule-based-scanner

```text
$key = 'community-events-' . md5( $location['ip'] );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-wp-community-events.php:316 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-wp-community-events.php:316 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 272. 使用弱加密算法或不安全哈希

- Finding ID: `17032f89bef5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-community-events.php:318`
- Scanner: rule-based-scanner

```text
$key = 'community-events-' . md5( $location['latitude'] . $location['longitude'] );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-wp-community-events.php:318 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-wp-community-events.php:318 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 273. 使用弱加密算法或不安全哈希

- Finding ID: `a8ff4e7bd042`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-ms-themes-list-table.php:514`
- Scanner: rule-based-scanner

```text
$checkbox_id = 'checkbox_' . md5( $theme->get( 'Name' ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-wp-ms-themes-list-table.php:514 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-wp-ms-themes-list-table.php:514 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 274. 使用弱加密算法或不安全哈希

- Finding ID: `6112e22b2d87`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/class-wp-plugins-list-table.php:990`
- Scanner: rule-based-scanner

```text
$checkbox_id = 'checkbox_' . md5( $plugin_file );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-wp-plugins-list-table.php:990 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-wp-plugins-list-table.php:990 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 275. 表单提交可能缺少 CSRF 保护

- Finding ID: `96dbd6994448`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/class-wp-screen.php:1070`
- Scanner: rule-based-scanner

```text
$form_start = "\n<form id='adv-settings' method='post'>\n";
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/class-wp-screen.php:1070 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/class-wp-screen.php:1070 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 276. 表单提交可能缺少 CSRF 保护

- Finding ID: `f68ffcb8e6f5`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/dashboard.php:247`
- Scanner: rule-based-scanner

```text
echo '<form method="post" class="dashboard-widget-control-form wp-clearfix">';
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/dashboard.php:247 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/dashboard.php:247 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 277. 使用弱加密算法或不安全哈希

- Finding ID: `41cf4df3639a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/dashboard.php:1198`
- Scanner: rule-based-scanner

```text
$cache_key = 'dash_v2_' . md5( $widget_id . '_' . $locale );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/dashboard.php:1198 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/dashboard.php:1198 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 278. 使用弱加密算法或不安全哈希

- Finding ID: `e837103ced61`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/dashboard.php:1298`
- Scanner: rule-based-scanner

```text
$cache_key = 'dash_v2_' . md5( $widget_id . '_' . $locale );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/dashboard.php:1298 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/dashboard.php:1298 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 279. 使用弱加密算法或不安全哈希

- Finding ID: `1022433fd021`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/dashboard.php:1814`
- Scanner: rule-based-scanner

```text
$key = md5( $_SERVER['HTTP_USER_AGENT'] );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/dashboard.php:1814 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/dashboard.php:1814 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 280. 使用弱加密算法或不安全哈希

- Finding ID: `972fa8bbb954`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/file.php:527`
- Scanner: rule-based-scanner

```text
$scrape_key   = md5( rand() );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/file.php:527 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/file.php:527 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 281. 使用弱加密算法或不安全哈希

- Finding ID: `e82d9c3268a5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/image.php:524`
- Scanner: rule-based-scanner

```text
$hash   = md5( $metadata['image']['data'] );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/image.php:524 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/image.php:524 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 282. 使用弱加密算法或不安全哈希

- Finding ID: `866d463de02c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/import.php:143`
- Scanner: rule-based-scanner

```text
$cache_key         = 'popular_importers_' . md5( $locale . $wp_version );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/import.php:143 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/import.php:143 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 283. 表单提交可能缺少 CSRF 保护

- Finding ID: `3fbd099a2f52`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/media.php:2342`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" method="post" action="<?php echo esc_url( $form_action_url ); ?>" class="<?php echo $form_class; ?>" id="<?php echo $type; ?>-form">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/media.php:2342 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/media.php:2342 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 284. 表单提交可能缺少 CSRF 保护

- Finding ID: `d265c84acd1f`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/media.php:2411`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" method="post" action="<?php echo esc_url( $form_action_url ); ?>" class="<?php echo $form_class; ?>" id="<?php echo $type; ?>-form">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/media.php:2411 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/media.php:2411 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 285. 表单提交可能缺少 CSRF 保护

- Finding ID: `6b0da439a6d4`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/media.php:2578`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" method="post" action="<?php echo esc_url( $form_action_url ); ?>" class="<?php echo $form_class; ?>" id="gallery-form">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/media.php:2578 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/media.php:2578 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 286. 表单提交可能缺少 CSRF 保护

- Finding ID: `35d0eae881fb`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/media.php:2884`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" method="post" action="<?php echo esc_url( $form_action_url ); ?>" class="<?php echo $form_class; ?>" id="library-form">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/media.php:2884 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/media.php:2884 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 287. 使用弱加密算法或不安全哈希

- Finding ID: `d78bd3ea78ac`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/misc.php:1468`
- Scanner: rule-based-scanner

```text
$hash            = md5( $value . time() . wp_rand() );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/misc.php:1468 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/misc.php:1468 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 288. 使用弱加密算法或不安全哈希

- Finding ID: `2d53267d8b7a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/misc.php:1588`
- Scanner: rule-based-scanner

```text
$key     = md5( $version );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/misc.php:1588 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/misc.php:1588 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 289. 表单提交可能缺少 CSRF 保护

- Finding ID: `620126184ec9`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/ms.php:872`
- Scanner: rule-based-scanner

```text
<form action="users.php?action=dodelete" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/ms.php:872 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/ms.php:872 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 290. 表单提交可能缺少 CSRF 保护

- Finding ID: `646e49a3d620`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/network.php:172`
- Scanner: rule-based-scanner

```text
echo '<form method="post">';
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/network.php:172 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/network.php:172 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 291. 使用弱加密算法或不安全哈希

- Finding ID: `2e418737e512`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/plugin-install.php:246`
- Scanner: rule-based-scanner

```text
$key  = md5( serialize( $args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/plugin-install.php:246 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/plugin-install.php:246 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 292. 表单提交可能缺少 CSRF 保护

- Finding ID: `6026d8c63b43`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/plugin-install.php:355`
- Scanner: rule-based-scanner

```text
<form method="post" enctype="multipart/form-data" class="wp-upload-form" action="<?php echo esc_url( self_admin_url( 'update.php?action=upload-plugin' ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/plugin-install.php:355 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/plugin-install.php:355 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 293. 表单提交可能缺少 CSRF 保护

- Finding ID: `9331a298c801`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/plugin-install.php:427`
- Scanner: rule-based-scanner

```text
<form id="plugin-filter" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/plugin-install.php:427 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/plugin-install.php:427 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 294. 使用弱加密算法或不安全哈希

- Finding ID: `4cfed2dc1fc5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/plugin.php:1348`
- Scanner: rule-based-scanner

```text
$collision_avoider = base_convert( substr( md5( $menu_slug . $menu_title ), -4 ), 16, 10 ) * 0.00001;
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/plugin.php:1348 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/plugin.php:1348 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 295. 表单提交可能缺少 CSRF 保护

- Finding ID: `49c7516c0f3e`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/post.php:2359`
- Scanner: rule-based-scanner

```text
<form id="toggle-custom-fields-form" method="post" action="<?php echo esc_url( admin_url( 'post.php' ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/post.php:2359 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/post.php:2359 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 296. 使用弱加密算法或不安全哈希

- Finding ID: `1d5a23bb8484`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/schema.php:1113`
- Scanner: rule-based-scanner

```text
$hostname = substr( md5( time() ), 0, 6 ) . '.' . $domain; // Very random hostname!
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/schema.php:1113 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/schema.php:1113 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 297. 表单提交可能缺少 CSRF 保护

- Finding ID: `7bcb63ea928d`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/template.php:1027`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" id="import-upload-form" method="post" class="wp-upload-form" action="<?php echo esc_url( wp_nonce_url( $action, 'import-upload' ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/template.php:1027 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/template.php:1027 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 298. 表单提交可能缺少 CSRF 保护

- Finding ID: `812abce9dd32`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/theme-install.php:198`
- Scanner: rule-based-scanner

```text
<form method="post" enctype="multipart/form-data" class="wp-upload-form" action="<?php echo esc_url( self_admin_url( 'update.php?action=upload-theme' ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/theme-install.php:198 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/theme-install.php:198 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 299. 使用弱加密算法或不安全哈希

- Finding ID: `11d16483422e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/includes/upgrade.php:963`
- Scanner: rule-based-scanner

```text
$wpdb->update( $wpdb->users, array( 'user_pass' => md5( $row->user_pass ) ), array( 'ID' => $row->ID ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/upgrade.php:963 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/upgrade.php:963 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 300. 表单提交可能缺少 CSRF 保护

- Finding ID: `6c88252b0f4b`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/includes/widgets.php:207`
- Scanner: rule-based-scanner

```text
$before_form           = isset( $sidebar_args['before_form'] ) ? $sidebar_args['before_form'] : '<form method="post">';
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/includes/widgets.php:207 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/includes/widgets.php:207 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 301. 表单提交可能缺少 CSRF 保护

- Finding ID: `b5bbc1dc1caf`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/install.php:111`
- Scanner: rule-based-scanner

```text
<form id="setup" method="post" action="install.php?step=2" novalidate="novalidate">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/install.php:111 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/install.php:111 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 302. 表单提交可能缺少 CSRF 保护

- Finding ID: `316451d9fef5`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/install.php:346`
- Scanner: rule-based-scanner

```text
echo '<form id="setup" method="post" action="?step=1">';
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/install.php:346 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/install.php:346 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 303. 表单提交可能缺少 CSRF 保护

- Finding ID: `a3137737e105`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/media-new.php:76`
- Scanner: rule-based-scanner

```text
<form enctype="multipart/form-data" method="post" action="<?php echo esc_url( admin_url( 'media-new.php' ) ); ?>" class="<?php echo esc_attr( $form_class ); ?>" id="file-form">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/media-new.php:76 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/media-new.php:76 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 304. 表单提交可能缺少 CSRF 保护

- Finding ID: `cd0df3f131c4`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/ms-delete-site.php:120`
- Scanner: rule-based-scanner

```text
<form method="post" name="deletedirect">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/ms-delete-site.php:120 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/ms-delete-site.php:120 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 305. 表单提交可能缺少 CSRF 保护

- Finding ID: `d918e2635035`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/my-sites.php:99`
- Scanner: rule-based-scanner

```text
<form id="myblogs" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/my-sites.php:99 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/my-sites.php:99 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 306. 表单提交可能缺少 CSRF 保护

- Finding ID: `3f61d72beb29`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/nav-menus.php:844`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( add_query_arg( array( 'action' => 'locations' ), admin_url( 'nav-menus.php' ) ) ); ?>">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/nav-menus.php:844 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/nav-menus.php:844 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 307. 表单提交可能缺少 CSRF 保护

- Finding ID: `a1c08cb88c16`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/nav-menus.php:1057`
- Scanner: rule-based-scanner

```text
<form id="nav-menu-meta" class="nav-menu-meta" method="post" enctype="multipart/form-data">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/nav-menus.php:1057 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/nav-menus.php:1057 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 308. 表单提交可能缺少 CSRF 保护

- Finding ID: `46cfb09da216`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/nav-menus.php:1068`
- Scanner: rule-based-scanner

```text
<form id="update-nav-menu" method="post" enctype="multipart/form-data">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/nav-menus.php:1068 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/nav-menus.php:1068 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 309. 表单提交可能缺少 CSRF 保护

- Finding ID: `34d3716f1baa`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/settings.php:154`
- Scanner: rule-based-scanner

```text
<form method="post" action="settings.php" novalidate="novalidate">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/settings.php:154 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/settings.php:154 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 310. 表单提交可能缺少 CSRF 保护

- Finding ID: `231d8ecee810`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/site-info.php:160`
- Scanner: rule-based-scanner

```text
<form method="post" action="site-info.php?action=update-site">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/site-info.php:160 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/site-info.php:160 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 311. 表单提交可能缺少 CSRF 保护

- Finding ID: `c9383990b41f`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/site-new.php:207`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( network_admin_url( 'site-new.php?action=add-site' ) ); ?>" novalidate="novalidate">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/site-new.php:207 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/site-new.php:207 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 312. 表单提交可能缺少 CSRF 保护

- Finding ID: `9daf97763bbb`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/site-settings.php:118`
- Scanner: rule-based-scanner

```text
<form method="post" action="site-settings.php?action=update-site">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/site-settings.php:118 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/site-settings.php:118 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 313. 表单提交可能缺少 CSRF 保护

- Finding ID: `c8e5d16768a8`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/site-themes.php:246`
- Scanner: rule-based-scanner

```text
<form method="post" action="site-themes.php?action=update-site">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/site-themes.php:246 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/site-themes.php:246 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 314. 表单提交可能缺少 CSRF 保护

- Finding ID: `12b2abd201f4`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/site-users.php:298`
- Scanner: rule-based-scanner

```text
<form method="post" action="site-users.php?action=update-site">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/site-users.php:298 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/site-users.php:298 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 315. 表单提交可能缺少 CSRF 保护

- Finding ID: `9215a607d5c1`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/site-users.php:317`
- Scanner: rule-based-scanner

```text
<form action="site-users.php?action=adduser" id="adduser" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/site-users.php:317 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/site-users.php:317 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 316. 表单提交可能缺少 CSRF 保护

- Finding ID: `ad0bdeee572c`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/sites.php:194`
- Scanner: rule-based-scanner

```text
<form action="sites.php?action=delete_sites" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/sites.php:194 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/sites.php:194 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 317. 表单提交可能缺少 CSRF 保护

- Finding ID: `426fbf9e4967`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/sites.php:407`
- Scanner: rule-based-scanner

```text
<form id="form-site-list" action="sites.php?action=allblogs" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/sites.php:407 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/sites.php:407 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 318. 表单提交可能缺少 CSRF 保护

- Finding ID: `f62ea120f5f3`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/themes.php:176`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( $_SERVER['REQUEST_URI'] ); ?>" style="display:inline;">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/themes.php:176 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/themes.php:176 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 319. 表单提交可能缺少 CSRF 保护

- Finding ID: `d48052bf993a`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/themes.php:196`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo $referer ? esc_url( $referer ) : ''; ?>" style="display:inline;">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/themes.php:196 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/themes.php:196 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 320. 表单提交可能缺少 CSRF 保护

- Finding ID: `28a27d8da33c`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/themes.php:474`
- Scanner: rule-based-scanner

```text
<form id="bulk-action-form" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/themes.php:474 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/themes.php:474 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 321. 表单提交可能缺少 CSRF 保护

- Finding ID: `298ecf121245`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/network/users.php:315`
- Scanner: rule-based-scanner

```text
<form id="form-user-list" action="users.php?action=allusers" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/network/users.php:315 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/network/users.php:315 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 322. 表单提交可能缺少 CSRF 保护

- Finding ID: `280caae10ab6`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-discussion.php:42`
- Scanner: rule-based-scanner

```text
<form method="post" action="options.php">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-discussion.php:42 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-discussion.php:42 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 323. 表单提交可能缺少 CSRF 保护

- Finding ID: `ddb3e6972aa5`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-general.php:70`
- Scanner: rule-based-scanner

```text
<form method="post" action="options.php" novalidate="novalidate">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-general.php:70 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-general.php:70 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 324. 表单提交可能缺少 CSRF 保护

- Finding ID: `7b9be2151b10`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-media.php:52`
- Scanner: rule-based-scanner

```text
<form action="options.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-media.php:52 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-media.php:52 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 325. 表单提交可能缺少 CSRF 保护

- Finding ID: `1ddc0d1532bc`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-permalink.php:219`
- Scanner: rule-based-scanner

```text
<form name="form" action="options-permalink.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-permalink.php:219 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-permalink.php:219 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 326. 表单提交可能缺少 CSRF 保护

- Finding ID: `cc3503c9efd1`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-permalink.php:475`
- Scanner: rule-based-scanner

```text
<form action="options-permalink.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-permalink.php:475 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-permalink.php:475 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 327. 表单提交可能缺少 CSRF 保护

- Finding ID: `9a9d234f1fcb`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-permalink.php:507`
- Scanner: rule-based-scanner

```text
<form action="options-permalink.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-permalink.php:507 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-permalink.php:507 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 328. 表单提交可能缺少 CSRF 保护

- Finding ID: `eb4459e87d61`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-permalink.php:542`
- Scanner: rule-based-scanner

```text
<form action="options-permalink.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-permalink.php:542 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-permalink.php:542 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 329. 表单提交可能缺少 CSRF 保护

- Finding ID: `be415b4153a1`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-privacy.php:273`
- Scanner: rule-based-scanner

```text
<form class="wp-create-privacy-page" method="post" action="">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-privacy.php:273 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-privacy.php:273 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 330. 表单提交可能缺少 CSRF 保护

- Finding ID: `5ba32ef21582`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-privacy.php:296`
- Scanner: rule-based-scanner

```text
<form method="post" action="">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-privacy.php:296 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-privacy.php:296 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 331. 表单提交可能缺少 CSRF 保护

- Finding ID: `3f73540d5bbf`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-reading.php:63`
- Scanner: rule-based-scanner

```text
<form method="post" action="options.php">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-reading.php:63 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-reading.php:63 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 332. 表单提交可能缺少 CSRF 保护

- Finding ID: `c1475ef2a2ba`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options-writing.php:65`
- Scanner: rule-based-scanner

```text
<form method="post" action="options.php">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options-writing.php:65 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options-writing.php:65 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 333. 表单提交可能缺少 CSRF 保护

- Finding ID: `07e1b0008b31`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/options.php:387`
- Scanner: rule-based-scanner

```text
<form name="form" action="options.php" method="post" id="all-options">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/options.php:387 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/options.php:387 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 334. 表单提交可能缺少 CSRF 保护

- Finding ID: `ead0e8802660`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/plugin-editor.php:284`
- Scanner: rule-based-scanner

```text
<form name="template" id="template" action="plugin-editor.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/plugin-editor.php:284 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/plugin-editor.php:284 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 335. 表单提交可能缺少 CSRF 保护

- Finding ID: `413a7c1aa1f9`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/plugins.php:398`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( $_SERVER['REQUEST_URI'] ); ?>" style="display:inline;">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/plugins.php:398 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/plugins.php:398 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 336. 表单提交可能缺少 CSRF 保护

- Finding ID: `6e988a1d3082`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/plugins.php:416`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo $referer ? esc_url( $referer ) : ''; ?>" style="display:inline;">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/plugins.php:416 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/plugins.php:416 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 337. 表单提交可能缺少 CSRF 保护

- Finding ID: `f92992598245`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/plugins.php:791`
- Scanner: rule-based-scanner

```text
<form method="post" id="bulk-action-form">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/plugins.php:791 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/plugins.php:791 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 338. 表单提交可能缺少 CSRF 保护

- Finding ID: `96b1342bff52`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/setup-config.php:133`
- Scanner: rule-based-scanner

```text
echo '<form id="setup" method="post" action="?step=0">';
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/setup-config.php:133 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/setup-config.php:133 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 339. 表单提交可能缺少 CSRF 保护

- Finding ID: `924e515875b3`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/setup-config.php:221`
- Scanner: rule-based-scanner

```text
<form method="post" action="setup-config.php?step=2">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/setup-config.php:221 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/setup-config.php:221 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 340. 表单提交可能缺少 CSRF 保护

- Finding ID: `c75d1ed21363`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/theme-editor.php:310`
- Scanner: rule-based-scanner

```text
<form name="template" id="template" action="theme-editor.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/theme-editor.php:310 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/theme-editor.php:310 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 341. 表单提交可能缺少 CSRF 保护

- Finding ID: `bbed579faf89`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/update-core.php:159`
- Scanner: rule-based-scanner

```text
echo '<form method="post" action="' . esc_url( $form_action ) . '" name="upgrade" class="upgrade">';
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/update-core.php:159 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/update-core.php:159 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 342. 表单提交可能缺少 CSRF 保护

- Finding ID: `e893775540b1`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/update-core.php:494`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( $form_action ); ?>" name="upgrade-plugins" class="upgrade">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/update-core.php:494 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/update-core.php:494 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 343. 使用弱加密算法或不安全哈希

- Finding ID: `5774a7b83730`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/update-core.php:580`
- Scanner: rule-based-scanner

```text
$checkbox_id = 'checkbox_' . md5( $plugin_file );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/update-core.php:580 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/update-core.php:580 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 344. 表单提交可能缺少 CSRF 保护

- Finding ID: `6955dd99d6a8`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/update-core.php:670`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( $form_action ); ?>" name="upgrade-themes" class="upgrade">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/update-core.php:670 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/update-core.php:670 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 345. 使用弱加密算法或不安全哈希

- Finding ID: `45ac69aed3b7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-admin/update-core.php:758`
- Scanner: rule-based-scanner

```text
$checkbox_id = 'checkbox_' . md5( $theme->get( 'Name' ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/update-core.php:758 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/update-core.php:758 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 346. 表单提交可能缺少 CSRF 保护

- Finding ID: `333b44709d83`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/update-core.php:828`
- Scanner: rule-based-scanner

```text
<form method="post" action="<?php echo esc_url( $form_action ); ?>" name="upgrade-translations" class="upgrade">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/update-core.php:828 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/update-core.php:828 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 347. 表单提交可能缺少 CSRF 保护

- Finding ID: `76f8f70ee110`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/users.php:335`
- Scanner: rule-based-scanner

```text
<form method="post" name="updateusers" id="updateusers">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/users.php:335 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/users.php:335 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 348. 表单提交可能缺少 CSRF 保护

- Finding ID: `48930665da73`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/users.php:513`
- Scanner: rule-based-scanner

```text
<form method="post" name="updateusers" id="updateusers">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/users.php:513 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/users.php:513 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 349. 表单提交可能缺少 CSRF 保护

- Finding ID: `ad646d161c8e`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/widgets-form.php:287`
- Scanner: rule-based-scanner

```text
<form action="widgets.php" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/widgets-form.php:287 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/widgets-form.php:287 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 350. 表单提交可能缺少 CSRF 保护

- Finding ID: `e47ac006cd2f`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/widgets-form.php:481`
- Scanner: rule-based-scanner

```text
<form action="" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/widgets-form.php:481 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/widgets-form.php:481 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 351. 表单提交可能缺少 CSRF 保护

- Finding ID: `129779ac2ed6`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-admin/widgets-form.php:564`
- Scanner: rule-based-scanner

```text
<form method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-admin/widgets-form.php:564 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-admin/widgets-form.php:564 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 352. 表单提交可能缺少 CSRF 保护

- Finding ID: `7eb843248926`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-content/themes/twentyeleven/inc/theme-options.php:353`
- Scanner: rule-based-scanner

```text
<form method="post" action="options.php">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-content/themes/twentyeleven/inc/theme-options.php:353 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-content/themes/twentyeleven/inc/theme-options.php:353 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 353. 表单提交可能缺少 CSRF 保护

- Finding ID: `0002c2ddb8e5`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-content/themes/twentytwentyone/inc/template-functions.php:423`
- Scanner: rule-based-scanner

```text
<form action="' . esc_url( site_url( 'wp-login.php?action=postpass', 'login_post' ) ) . '" class="post-password-form" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-content/themes/twentytwentyone/inc/template-functions.php:423 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-content/themes/twentytwentyone/inc/template-functions.php:423 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 354. 使用弱加密算法或不安全哈希

- Finding ID: `2c898d592fcf`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/module.tag.apetag.php:314`
- Scanner: rule-based-scanner

```text
$destination_filename = $this->inline_attachments.DIRECTORY_SEPARATOR.md5($info['filenamepath']).'_'.$thisfile_ape_items_current['data_offset'];
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ID3/module.tag.apetag.php:314 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ID3/module.tag.apetag.php:314 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 355. 使用弱加密算法或不安全哈希

- Finding ID: `b3f7c8022866`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ID3/module.tag.id3v2.php:1474`
- Scanner: rule-based-scanner

```text
$destination_filename = $dir.DIRECTORY_SEPARATOR.md5($info['filenamepath']).'_'.$frame_offset;
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ID3/module.tag.id3v2.php:1474 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ID3/module.tag.id3v2.php:1474 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 356. 使用弱加密算法或不安全哈希

- Finding ID: `83a52e99d3bb`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/SMTP.php:648`
- Scanner: rule-based-scanner

```text
$key = pack('H*', md5($key));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/PHPMailer/SMTP.php:648 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/PHPMailer/SMTP.php:648 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 357. 使用弱加密算法或不安全哈希

- Finding ID: `cbb4de0ec435`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/PHPMailer/SMTP.php:656`
- Scanner: rule-based-scanner

```text
return md5($k_opad . pack('H*', md5($k_ipad . $data)));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/PHPMailer/SMTP.php:656 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/PHPMailer/SMTP.php:656 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 358. 使用弱加密算法或不安全哈希

- Finding ID: `319545226f33`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Author.php:102`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Author.php:102 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Author.php:102 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 359. 使用弱加密算法或不安全哈希

- Finding ID: `3c2f2165f1dc`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Cache/Memcache.php:99`
- Scanner: rule-based-scanner

```text
$this->name = $this->options['extras']['prefix'] . md5("$name:$type");
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Cache/Memcache.php:99 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/Memcache.php:99 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 360. 使用弱加密算法或不安全哈希

- Finding ID: `adf1065edd07`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Cache/Memcached.php:95`
- Scanner: rule-based-scanner

```text
$this->name = $this->options['extras']['prefix'] . md5("$name:$type");
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Cache/Memcached.php:95 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Cache/Memcached.php:95 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 361. 使用弱加密算法或不安全哈希

- Finding ID: `5f2003b1d767`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Caption.php:120`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Caption.php:120 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Caption.php:120 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 362. 使用弱加密算法或不安全哈希

- Finding ID: `a464fc29915f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Category.php:115`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Category.php:115 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Category.php:115 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 363. 使用弱加密算法或不安全哈希

- Finding ID: `f6eca6591c3c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Copyright.php:92`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Copyright.php:92 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Copyright.php:92 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 364. 使用弱加密算法或不安全哈希

- Finding ID: `7a915619341a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Credit.php:101`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Credit.php:101 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Credit.php:101 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 365. 使用弱加密算法或不安全哈希

- Finding ID: `03ee75fc2d22`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Enclosure.php:271`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Enclosure.php:271 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Enclosure.php:271 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 366. 使用弱加密算法或不安全哈希

- Finding ID: `ccb88c55b26f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Item.php:116`
- Scanner: rule-based-scanner

```text
return md5(serialize($this->data));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Item.php:116 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Item.php:116 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 367. 使用弱加密算法或不安全哈希

- Finding ID: `49b06104ef04`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Rating.php:92`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Rating.php:92 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Rating.php:92 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 368. 使用弱加密算法或不安全哈希

- Finding ID: `a38a753bd76d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Restriction.php:101`
- Scanner: rule-based-scanner

```text
return md5(serialize($this));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Restriction.php:101 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Restriction.php:101 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 369. 使用弱加密算法或不安全哈希

- Finding ID: `64056a76413c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/SimplePie/Source.php:73`
- Scanner: rule-based-scanner

```text
return md5(serialize($this->data));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/SimplePie/Source.php:73 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/SimplePie/Source.php:73 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 370. 使用弱加密算法或不安全哈希

- Finding ID: `7db238da39c8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/block-supports/elements.php:19`
- Scanner: rule-based-scanner

```text
return 'wp-elements-' . md5( serialize( $block ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/block-supports/elements.php:19 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/block-supports/elements.php:19 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 371. 使用弱加密算法或不安全哈希

- Finding ID: `55e36bae5f84`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/block-supports/settings.php:21`
- Scanner: rule-based-scanner

```text
return 'wp-settings-' . md5( serialize( $block ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/block-supports/settings.php:21 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/block-supports/settings.php:21 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 372. 使用弱加密算法或不安全哈希

- Finding ID: `9f6b41c0eb40`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/bookmark.php:153`
- Scanner: rule-based-scanner

```text
$key   = md5( serialize( $parsed_args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/bookmark.php:153 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/bookmark.php:153 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 373. 使用弱加密算法或不安全哈希

- Finding ID: `51ecfbad6c87`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-phpass.php:83`
- Scanner: rule-based-scanner

```text
md5(microtime() . $this->random_state);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-phpass.php:83 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-phpass.php:83 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 374. 使用弱加密算法或不安全哈希

- Finding ID: `c120fa711963`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-phpass.php:84`
- Scanner: rule-based-scanner

```text
$output .= md5($this->random_state, TRUE);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-phpass.php:84 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-phpass.php:84 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 375. 使用弱加密算法或不安全哈希

- Finding ID: `4cf2554d0547`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-phpass.php:152`
- Scanner: rule-based-scanner

```text
$hash = md5($salt . $password, TRUE);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-phpass.php:152 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-phpass.php:152 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 376. 使用弱加密算法或不安全哈希

- Finding ID: `a9083ab0c8f7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-phpass.php:154`
- Scanner: rule-based-scanner

```text
$hash = md5($hash . $password, TRUE);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-phpass.php:154 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-phpass.php:154 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 377. 使用弱加密算法或不安全哈希

- Finding ID: `f8b11774372b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-pop3.php:194`
- Scanner: rule-based-scanner

```text
$APOPString = md5($AuthString);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-pop3.php:194 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-pop3.php:194 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 378. 使用弱加密算法或不安全哈希

- Finding ID: `ad97942e1076`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-simplepie.php:745`
- Scanner: rule-based-scanner

```text
return md5(serialize($this->data));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-simplepie.php:745 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-simplepie.php:745 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 379. 使用弱加密算法或不安全哈希

- Finding ID: `e99a696d8b3d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-snoopy.php:1218`
- Scanner: rule-based-scanner

```text
$this->_mime_boundary = "Snoopy".md5(uniqid(microtime()));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-snoopy.php:1218 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-snoopy.php:1218 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 380. 使用弱加密算法或不安全哈希

- Finding ID: `5fe547306f6d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-comment-query.php:451`
- Scanner: rule-based-scanner

```text
$key          = md5( serialize( $_args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-comment-query.php:451 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-comment-query.php:451 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 381. 使用弱加密算法或不安全哈希

- Finding ID: `4006513217e8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-comment-query.php:1026`
- Scanner: rule-based-scanner

```text
$key          = md5( serialize( wp_array_slice_assoc( $this->query_vars, array_keys( $this->query_var_defaults ) ) ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-comment-query.php:1026 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-comment-query.php:1026 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 382. 使用弱加密算法或不安全哈希

- Finding ID: `c1b879fc5b96`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-embed.php:235`
- Scanner: rule-based-scanner

```text
$key_suffix    = md5( $url . serialize( $attr ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-embed.php:235 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-embed.php:235 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 383. 使用弱加密算法或不安全哈希

- Finding ID: `fd9d3fd4c61b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-network-query.php:249`
- Scanner: rule-based-scanner

```text
$key          = md5( serialize( $_args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-network-query.php:249 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-network-query.php:249 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 384. 使用弱加密算法或不安全哈希

- Finding ID: `26e35472a4a7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-oembed-controller.php:176`
- Scanner: rule-based-scanner

```text
$cache_key = 'oembed_' . md5( serialize( $args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-oembed-controller.php:176 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-oembed-controller.php:176 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 385. 使用弱加密算法或不安全哈希

- Finding ID: `af8077e8980f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-query.php:1130`
- Scanner: rule-based-scanner

```text
$this->query_vars_hash    = md5( serialize( $this->query_vars ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-query.php:1130 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-query.php:1130 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 386. 使用弱加密算法或不安全哈希

- Finding ID: `925165ef23e3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-query.php:1904`
- Scanner: rule-based-scanner

```text
$hash = md5( serialize( $this->query_vars ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-query.php:1904 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-query.php:1904 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 387. 使用弱加密算法或不安全哈希

- Finding ID: `3f049186ceea`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-query.php:2817`
- Scanner: rule-based-scanner

```text
$key          = md5( $comments_request );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-query.php:2817 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-query.php:2817 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 388. 使用弱加密算法或不安全哈希

- Finding ID: `2a743f246889`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-query.php:3396`
- Scanner: rule-based-scanner

```text
$comment_key          = md5( $comments_request );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-query.php:3396 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-query.php:3396 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 389. 使用弱加密算法或不安全哈希

- Finding ID: `d4b03d33032f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-query.php:4879`
- Scanner: rule-based-scanner

```text
$key = md5( serialize( $args ) . $sql );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-query.php:4879 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-query.php:4879 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 390. 使用弱加密算法或不安全哈希

- Finding ID: `1bf82f4050f3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-recovery-mode-cookie-service.php:142`
- Scanner: rule-based-scanner

```text
return sha1( $random );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-recovery-mode-cookie-service.php:142 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-recovery-mode-cookie-service.php:142 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 391. 使用弱加密算法或不安全哈希

- Finding ID: `3a72c2ca23db`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-session-tokens.php:75`
- Scanner: rule-based-scanner

```text
return sha1( $token );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-session-tokens.php:75 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-session-tokens.php:75 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 392. 使用弱加密算法或不安全哈希

- Finding ID: `7eb9d80f27d1`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-site-query.php:357`
- Scanner: rule-based-scanner

```text
$key          = md5( serialize( $_args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-site-query.php:357 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-site-query.php:357 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 393. 使用弱加密算法或不安全哈希

- Finding ID: `6d2966ab1a57`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-term-query.php:1178`
- Scanner: rule-based-scanner

```text
$key          = md5( serialize( $cache_args ) . serialize( $taxonomies ) . $sql );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-term-query.php:1178 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-term-query.php:1178 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 394. 使用弱加密算法或不安全哈希

- Finding ID: `a2763d1dbb0a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-text-diff-renderer-table.php:490`
- Scanner: rule-based-scanner

```text
$count_key1 = md5( $string1 );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-text-diff-renderer-table.php:490 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-text-diff-renderer-table.php:490 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 395. 使用弱加密算法或不安全哈希

- Finding ID: `ffec0d4fecd4`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-text-diff-renderer-table.php:491`
- Scanner: rule-based-scanner

```text
$count_key2 = md5( $string2 );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-text-diff-renderer-table.php:491 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-text-diff-renderer-table.php:491 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 396. 使用弱加密算法或不安全哈希

- Finding ID: `270e52da0183`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-text-diff-renderer-table.php:504`
- Scanner: rule-based-scanner

```text
$difference_key = md5( implode( ',', $chars1 ) . ':' . implode( ',', $chars2 ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-text-diff-renderer-table.php:504 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-text-diff-renderer-table.php:504 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 397. 使用弱加密算法或不安全哈希

- Finding ID: `9b8be36fe4b7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-theme.php:280`
- Scanner: rule-based-scanner

```text
$this->cache_hash = md5( $this->theme_root . '/' . $this->stylesheet );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-theme.php:280 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-theme.php:280 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 398. 使用弱加密算法或不安全哈希

- Finding ID: `84d49553f5c5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp-user-query.php:1057`
- Scanner: rule-based-scanner

```text
$key          = md5( $sql );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp-user-query.php:1057 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp-user-query.php:1057 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 399. 使用弱加密算法或不安全哈希

- Finding ID: `1397b261f075`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/class-wp.php:508`
- Scanner: rule-based-scanner

```text
$wp_etag           = '"' . md5( $wp_last_modified ) . '"';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/class-wp.php:508 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/class-wp.php:508 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 400. 表单提交可能缺少 CSRF 保护

- Finding ID: `160c83d1e8b6`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-includes/comment-template.php:2701`
- Scanner: rule-based-scanner

```text
'<form action="%s" method="post" id="%s" class="%s"%s>',
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/comment-template.php:2701 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/comment-template.php:2701 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 401. 使用弱加密算法或不安全哈希

- Finding ID: `306f97ad6419`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/cron.php:123`
- Scanner: rule-based-scanner

```text
$key       = md5( serialize( $event->args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/cron.php:123 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/cron.php:123 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 402. 使用弱加密算法或不安全哈希

- Finding ID: `1122df614c1a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/cron.php:301`
- Scanner: rule-based-scanner

```text
$key = md5( serialize( $event->args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/cron.php:301 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/cron.php:301 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 403. 使用弱加密算法或不安全哈希

- Finding ID: `ebd77f08d92f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/cron.php:511`
- Scanner: rule-based-scanner

```text
$key   = md5( serialize( $args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/cron.php:511 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/cron.php:511 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 404. 使用弱加密算法或不安全哈希

- Finding ID: `13ac01b9d017`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/cron.php:611`
- Scanner: rule-based-scanner

```text
$key     = md5( serialize( $args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/cron.php:611 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/cron.php:611 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 405. 使用弱加密算法或不安全哈希

- Finding ID: `5d3fb0ae5ee6`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/cron.php:784`
- Scanner: rule-based-scanner

```text
$key = md5( serialize( $args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/cron.php:784 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/cron.php:784 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 406. 使用弱加密算法或不安全哈希

- Finding ID: `13b9bb3d8c95`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/cron.php:1274`
- Scanner: rule-based-scanner

```text
$key = md5( serialize( $args['args'] ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/cron.php:1274 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/cron.php:1274 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 407. 使用弱加密算法或不安全哈希

- Finding ID: `e099e8674040`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/default-constants.php:250`
- Scanner: rule-based-scanner

```text
define( 'COOKIEHASH', md5( $siteurl ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/default-constants.php:250 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/default-constants.php:250 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 408. 表单提交可能缺少 CSRF 保护

- Finding ID: `83d9371784c4`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-includes/general-template.php:589`
- Scanner: rule-based-scanner

```text
'<form name="%1$s" id="%1$s" action="%2$s" method="post">',
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:589 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:589 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 409. 使用弱加密算法或不安全哈希

- Finding ID: `9610b83dd140`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2059`
- Scanner: rule-based-scanner

```text
$key     = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:2059 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:2059 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 410. 使用弱加密算法或不安全哈希

- Finding ID: `d2c55bdea467`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2084`
- Scanner: rule-based-scanner

```text
$key     = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:2084 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:2084 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 411. 使用弱加密算法或不安全哈希

- Finding ID: `aee05fb4affb`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2108`
- Scanner: rule-based-scanner

```text
$key     = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:2108 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:2108 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 412. 使用弱加密算法或不安全哈希

- Finding ID: `342248c953d5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2134`
- Scanner: rule-based-scanner

```text
$key     = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:2134 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:2134 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 413. 使用弱加密算法或不安全哈希

- Finding ID: `6980a0fffe5c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2173`
- Scanner: rule-based-scanner

```text
$key     = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:2173 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:2173 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 414. 使用弱加密算法或不安全哈希

- Finding ID: `2f0eb4cbb76f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/general-template.php:2239`
- Scanner: rule-based-scanner

```text
$key   = md5( $m . $monthnum . $year );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/general-template.php:2239 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/general-template.php:2239 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 415. 使用弱加密算法或不安全哈希

- Finding ID: `91d65da14d70`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/l10n.php:1190`
- Scanner: rule-based-scanner

```text
$md5_filename = $file_base . '-' . md5( $relative ) . '.json';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/l10n.php:1190 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/l10n.php:1190 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 416. 使用弱加密算法或不安全哈希

- Finding ID: `d7cb5024d846`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/link-template.php:1991`
- Scanner: rule-based-scanner

```text
$key          = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/link-template.php:1991 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/link-template.php:1991 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 417. 使用弱加密算法或不安全哈希

- Finding ID: `6ef8647d7ea2`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/link-template.php:4502`
- Scanner: rule-based-scanner

```text
$email_hash = md5( strtolower( trim( $email ) ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/link-template.php:4502 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/link-template.php:4502 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 418. 使用弱加密算法或不安全哈希

- Finding ID: `ace1f2d48e80`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-blogs.php:135`
- Scanner: rule-based-scanner

```text
$key  = md5( $fields['domain'] . $fields['path'] );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-blogs.php:135 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-blogs.php:135 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 419. 使用弱加密算法或不安全哈希

- Finding ID: `fc0baf10dfb5`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-blogs.php:153`
- Scanner: rule-based-scanner

```text
$key  = md5( $fields['domain'] );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-blogs.php:153 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-blogs.php:153 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 420. 使用弱加密算法或不安全哈希

- Finding ID: `14dbcc96211e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-blogs.php:269`
- Scanner: rule-based-scanner

```text
$key = md5( $details->domain . $details->path );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-blogs.php:269 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-blogs.php:269 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 421. 使用弱加密算法或不安全哈希

- Finding ID: `57100970f2f2`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-files.php:58`
- Scanner: rule-based-scanner

```text
$wp_etag          = '"' . md5( $wp_last_modified ) . '"';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-files.php:58 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-files.php:58 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 422. 使用弱加密算法或不安全哈希

- Finding ID: `9be102985b01`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:342`
- Scanner: rule-based-scanner

```text
$id     = wp_cache_get( md5( $domain . $path ), 'blog-id-cache' );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:342 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:342 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 423. 使用弱加密算法或不安全哈希

- Finding ID: `fa97c2d88ace`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:361`
- Scanner: rule-based-scanner

```text
wp_cache_set( md5( $domain . $path ), -1, 'blog-id-cache' );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:361 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:361 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 424. 使用弱加密算法或不安全哈希

- Finding ID: `febc7bc0ec76`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:365`
- Scanner: rule-based-scanner

```text
wp_cache_set( md5( $domain . $path ), $id, 'blog-id-cache' );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:365 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:365 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 425. 使用弱加密算法或不安全哈希

- Finding ID: `38752c7ad19d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:788`
- Scanner: rule-based-scanner

```text
$key = substr( md5( time() . wp_rand() . $domain ), 0, 16 );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:788 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:788 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 426. 使用弱加密算法或不安全哈希

- Finding ID: `ca24ca77c0d6`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:857`
- Scanner: rule-based-scanner

```text
$key        = substr( md5( time() . wp_rand() . $user_email ), 0, 16 );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:857 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:857 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 427. 使用弱加密算法或不安全哈希

- Finding ID: `100493003abb`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-functions.php:2731`
- Scanner: rule-based-scanner

```text
$hash            = md5( $value . time() . mt_rand() );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-functions.php:2731 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-functions.php:2731 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 428. 使用弱加密算法或不安全哈希

- Finding ID: `db0d0b5d69f1`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/ms-site.php:992`
- Scanner: rule-based-scanner

```text
$domain_path_key = md5( $blog->domain . $blog->path );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/ms-site.php:992 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/ms-site.php:992 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 429. 使用弱加密算法或不安全哈希

- Finding ID: `38ede0be4bde`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/pluggable.php:2577`
- Scanner: rule-based-scanner

```text
$check = hash_equals( $hash, md5( $password ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/pluggable.php:2577 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/pluggable.php:2577 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 430. 使用弱加密算法或不安全哈希

- Finding ID: `2a0be9ed194a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/pluggable.php:2726`
- Scanner: rule-based-scanner

```text
$rnd_value  = md5( uniqid( microtime() . mt_rand(), true ) . $seed );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/pluggable.php:2726 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/pluggable.php:2726 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 431. 使用弱加密算法或不安全哈希

- Finding ID: `8649f9519a85`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/pluggable.php:2727`
- Scanner: rule-based-scanner

```text
$rnd_value .= sha1( $rnd_value );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/pluggable.php:2727 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/pluggable.php:2727 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 432. 使用弱加密算法或不安全哈希

- Finding ID: `840704db6b37`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/pluggable.php:2728`
- Scanner: rule-based-scanner

```text
$rnd_value .= sha1( $rnd_value . $seed );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/pluggable.php:2728 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/pluggable.php:2728 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 433. 使用弱加密算法或不安全哈希

- Finding ID: `616eca4e6d72`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/pluggable.php:2729`
- Scanner: rule-based-scanner

```text
$seed       = md5( $seed . $rnd_value );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/pluggable.php:2729 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/pluggable.php:2729 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 434. 表单提交可能缺少 CSRF 保护

- Finding ID: `132e2513d182`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-includes/post-template.php:1768`
- Scanner: rule-based-scanner

```text
$output = '<form action="' . esc_url( site_url( 'wp-login.php?action=postpass', 'login_post' ) ) . '" class="post-password-form" method="post">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/post-template.php:1768 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/post-template.php:1768 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 435. 使用弱加密算法或不安全哈希

- Finding ID: `dfdda58119e6`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/post.php:5721`
- Scanner: rule-based-scanner

```text
$hash      = md5( $page_path . serialize( $post_type ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/post.php:5721 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/post.php:5721 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 436. 使用弱加密算法或不安全哈希

- Finding ID: `ea302d3992f4`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/query.php:1156`
- Scanner: rule-based-scanner

```text
$key          = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/query.php:1156 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/query.php:1156 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 437. 使用弱加密算法或不安全哈希

- Finding ID: `543b8524d6f8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/query.php:1199`
- Scanner: rule-based-scanner

```text
$key          = md5( $query );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/query.php:1199 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/query.php:1199 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 438. 使用弱加密算法或不安全哈希

- Finding ID: `6e1ebf683116`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php:1022`
- Scanner: rule-based-scanner

```text
$actual      = md5( $data );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php:1022 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php:1022 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 439. 使用弱加密算法或不安全哈希

- Finding ID: `0191bd9e8cdc`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-pattern-directory-controller.php:408`
- Scanner: rule-based-scanner

```text
return 'wp_remote_block_patterns_' . md5( serialize( $query_args ) );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/rest-api/endpoints/class-wp-rest-pattern-directory-controller.php:408 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-pattern-directory-controller.php:408 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 440. 使用弱加密算法或不安全哈希

- Finding ID: `ef57cc2128d4`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/rest-api/endpoints/class-wp-rest-url-details-controller.php:442`
- Scanner: rule-based-scanner

```text
return 'g_url_details_response_' . md5( $url );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/rest-api/endpoints/class-wp-rest-url-details-controller.php:442 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/rest-api/endpoints/class-wp-rest-url-details-controller.php:442 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 441. 使用弱加密算法或不安全哈希

- Finding ID: `13dd33105c6a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/rss.php:813`
- Scanner: rule-based-scanner

```text
return md5( $url );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/rss.php:813 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/rss.php:813 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 442. 使用弱加密算法或不安全哈希

- Finding ID: `112b8e033203`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/taxonomy.php:874`
- Scanner: rule-based-scanner

```text
$cache_key    = 'get_objects_in_term:' . md5( $sql ) . ":$last_changed";
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/taxonomy.php:874 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/taxonomy.php:874 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 443. 使用弱加密算法或不安全哈希

- Finding ID: `319efcb01789`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/wp-includes/user.php:3685`
- Scanner: rule-based-scanner

```text
$hash           = md5( $_POST['email'] . time() . wp_rand() );
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-includes/user.php:3685 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-includes/user.php:3685 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 444. 表单提交可能缺少 CSRF 保护

- Finding ID: `c8439b024acc`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-signup.php:398`
- Scanner: rule-based-scanner

```text
<form id="setupform" method="post" action="wp-signup.php">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-signup.php:398 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-signup.php:398 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 445. 表单提交可能缺少 CSRF 保护

- Finding ID: `2f113a61bfe4`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-signup.php:625`
- Scanner: rule-based-scanner

```text
<form id="setupform" method="post" action="wp-signup.php" novalidate="novalidate">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-signup.php:625 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-signup.php:625 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 446. 表单提交可能缺少 CSRF 保护

- Finding ID: `2ef106e5cd4b`
- Category: CSRF
- Severity: Medium
- Confidence: Low
- Location: `src/wp-signup.php:768`
- Scanner: rule-based-scanner

```text
<form id="setupform" method="post" action="wp-signup.php">
```

Scanner evidence: 规则 `csrf-missing-token` 命中了高风险代码模式。

Recommendation: 为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 操作改变服务器状态; 请求可由跨域页面发起; 验证 CSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/wp-signup.php:768 |
| 操作改变服务器状态 | Unknown | - | - |
| 缺少 CSRF Token 校验 | Supported | rule-based-scanner | 规则 `csrf-missing-token` 命中了高风险代码模式。 |
| 请求可由跨域页面发起 | Unknown | - | - |
| 验证 CSRF 是否可触发 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/wp-signup.php:768 |
| rule-based-scanner | no_csrf_token | Supported | low | 规则 `csrf-missing-token` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
