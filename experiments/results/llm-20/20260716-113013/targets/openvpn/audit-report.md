# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\openvpn-master`
- Source files: 298
- Languages: C(140), C/C++(138), Python(6), Shell(14)
- Frameworks: None detected
- Dependency files: None found
- Entry points: 3
- Symbols indexed: 21
- Data-flow facts: 885

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 224
- Critical / High: 39
- Priority triage: 1
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{"raw": 266, "after_filter": 224, "after_dedup": 224, "security": 224, "quality": 0, "priority": 1, "review": 38, "context": 185}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0444, "total_input_tokens": 16608, "total_output_tokens": 4483, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 1987, "output_tokens": 1434, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5752, "output_tokens": 1572, "cost_cny": 0.0089}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 8869, "output_tokens": 1477, "cost_cny": 0.0355}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 1987, "output_tokens": 1434, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5752, "output_tokens": 1572, "cost_cny": 0.0089}, "deepseek:judge": {"calls": 3, "input_tokens": 8869, "output_tokens": 1477, "cost_cny": 0.0355}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | completed | 检索到历史审计记忆: 0 已确认, 0 已排除, 224 待验证 (来自 2026-07-16T03:20:57). |
| recon-agent | repository_analysis | completed | 识别 298 个源码文件、0 个依赖文件、3 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / unknown; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 224 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/secret_presence_check |
| evidence-planner | iterative_verification | completed | 1d8587cf80f5: 1 轮迭代，覆盖率 0.60，裁决 Needs Review。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 1a8adb241689: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 98bd1cec4499: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | d0b1c4ae1e2e: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 209b274a47fb: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | ce72a722136b: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | e45fb97b3394: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 5ddf85ba09bf: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | e3c8426eaee9: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 599d548bbf06: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 0807a6aae4e1: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | bd5ba15a0fd7: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 991cea440e7c: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 879257d7f70f: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 8a371687be54: 1 轮迭代，覆盖率 0.40，裁决 Needs Verification。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d57668bd76d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c6d171ec9da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eca358c022f3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，50b801ae3545 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，35427788255b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，db138343cc5c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f56a3c6116ee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，52865a5e51c1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0300d0a86706 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，657f8e430998 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aacb6b645acc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a6cddc6bbcfb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8b00531d050e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4574bd79c706 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e360ce406fb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，66b0061682d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4752cac720b8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e6392f32d8f8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0805e645aa93 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7814516be9a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，33cc33aa6685 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7e532b11daf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b0570e68a1d7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a1ab8eee092c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，92e60cd866d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，faf0794cc68c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，efb731612dc7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ff95ffb1929 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7bcb32052e9e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，37057d0385be 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9077786d0ed8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b499ccd715dc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，344b2986a8ea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b75e3e4ae85 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，77e2ff58a715 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2064370c441b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，059ac4e1e7a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0c590c09de4d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cbebcf7173ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9346ed697352 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3c4a80cfe30d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，90af6d2db5b6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，26d2c6f88f91 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ef8ad7645830 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9badfe8420ff 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，eb5ad52237b1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，deca6889c8e2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f8b8bb4379c6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a15a8f1db1d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3868dea42f45 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8efd70a07109 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69ee8b8f9d43 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2b9872d34b98 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4a0337a8e29e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，136d0306714c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a79c674e18cf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，47512eeb0edd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，16a6eae4fdbf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，87713a90dfab 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ee08d6e48043 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93af565e8de2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b118a2d6d307 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7f80c5dadf88 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2abbf277904a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，88efe04b6910 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，242e7e9c6357 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9fcc5758c39e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e58708d547c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b875141fbefe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b03cf4b4a19f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，13fc16d1c3c5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17f869cfea04 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b820ae48de67 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e2c60113c35 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，616aa1b4f6d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19ef525433be 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dfc189f72704 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1427d9399aae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa4f876f5b18 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3e757a9b116 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cac74d279e0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dad4ad0f12d4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，068836b21b0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0a67b31f8a0a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b116b008d862 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a9ee49bbe313 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2499a1fd2184 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ea3950f026e3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，474aca45a1fc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，588bc15dc5c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d6088dcc1e75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，de9bad4b0fdd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e00f81c1ecb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，521a33e9e006 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b4179b008dc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7d3f803d81f4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7cb3a1a81bf1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c17c09063e0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e98fef0ff16f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb5d8a0fc335 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，209a69ca2f3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c66113eb73b0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4502ae7f9b35 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b55119741495 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d32cc5a3291d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，54df6b32fc45 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，efbc2f9b83d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f4f2bd0ee5d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6a336fde4607 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，29cf1bf5e834 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f39f2ce239d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，80f43b19b94d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a9cb651ce888 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c000f0439350 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cb2a5c081235 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，54f22410a4da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fc81097cdda7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4f2aad1a6a77 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0520ff41733 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c14cc2539fee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，12ba873c4d5b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff8f828a8350 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e0ddd0d1aca2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3e501325a7ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5dd709ab6cdf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae3b139ba50c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，de6dce29312e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba807fa48981 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c287563e71bb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e9e7cbc41ba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，45d2adcec6d1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，527fe78e1c38 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，34590dc5c50c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，92dc0d870e6c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85fff8548081 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b4cfb94a743b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4bc24980a95c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5aafdb54706b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，98b445adc4c9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，be1747a4603e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，000c7fe7a42d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，63bbeafc6dca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f7b0086e76da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9205f0e0e47e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2d05db89ec94 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3598f70f1201 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6ed2f619ceae 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e0b227c4f65 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c51dd422b323 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，842e522e2d89 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1115d5afbbe8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7826a1028330 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9ade3b22b7a7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bc31cfefa229 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，40bc320e1767 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，add80e55bad3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e727ef8ac24 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d9362014d25b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，665e55437e23 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e6a9ce19c26e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d6919b038af3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1ac31509bbca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，373d45b10959 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8f4829294c58 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ca93f27a0ff2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3060dc476914 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85ff5500e1b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，60a3fc6b7398 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，210691b9c481 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f6cf41364998 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bf1a046f1a2f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3a686581624f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a27df0eb6cd1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f307a2da0fcb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69b1db4070b2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，60043719c138 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f4ac07bf502d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d40ce3e3b4b2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2dc3faa6bafd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，863b5f62d52b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0e9a40e2be09 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，912630e0b12b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7fc6258f85f9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1f99f7992852 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a3736819f863 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ac7494a75e37 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b8cef5f290c6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，44bd989e9dbc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dd455bd337e5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97ae8e1635ca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42bce1d59f60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，694334a7f57a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dadb8c4f10e0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，25d79d63aff3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85050ad6ca29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e2cf44e67b79 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b689e550e47f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5cb1fcd6d01d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a7d1438bc89e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5a8dd8f616d6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，23c1c07d4de8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，51b0747ae9d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e000b31c0481 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，576592316bfe 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e340075604c0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3342fd5d64a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1e22c422fae4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8abbc0efa84e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9e81e65c2895 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 224
- Reviewed findings: 3
- Validation artifacts: 15
- Evidence graphs: 224
- Evidence ledger entries: 690

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 213 | 3.33s | Rule scanner completed with 213 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\openvpn\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 38 | 17.79s | Semgrep completed with 38 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\openvpn\tool-execution\semgrep-execution.json |
| gitleaks | completed | 15 | 0.96s | Gitleaks completed with 15 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\openvpn\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch` | 489 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| High | review | Buffer Overflow | `src/openvpn/auth_token.c` | 344 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/crypto_openssl.c` | 709 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/env_set.c` | 310 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/init.c` | 762 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/init.c` | 1670 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/manage.c` | 1901 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/manage.c` | 2219 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/misc.c` | 186 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/mstats.c` | 102 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/mudp.c` | 341 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/mudp.c` | 345 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/mudp.c` | 349 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/mudp.c` | 353 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/mudp.c` | 357 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/networking_iproute2.c` | 437 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/networking_sitnl.c` | 206 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/networking_sitnl.c` | 208 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/ntlm.c` | 290 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/ntlm.c` | 294 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/ntlm.c` | 393 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/options.c` | 5136 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/ps.c` | 350 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/route.c` | 3233 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/route.c` | 3254 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 844 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 872 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 1513 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 4051 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socks.c` | 440 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/ssl_mbedtls.c` | 1537 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Secret Exposure | `src/openvpn/ssl_openssl.c` | 593 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Buffer Overflow | `src/openvpn/status.c` | 248 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/tun.c` | 3373 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/win32.c` | 921 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/win32.c` | 934 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/win32.c` | 979 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/plugins/auth-pam/auth-pam.c` | 345 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/plugins/auth-pam/utils.c` | 83 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 16 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 30 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 52 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 55 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 61 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 67 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 75 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 94 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 154 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 181 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 230 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 252 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 253 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 259 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 265 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 272 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 279 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 319 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/build.yaml` | 350 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/coverity-scan.yml` | 13 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/coverity-scan.yml` | 25 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/coverity-scan.yml` | 65 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/options_util.c` | 50 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/options_util.c` | 83 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_mbedtls.c` | 320 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_mbedtls.c` | 329 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 102 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 176 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 212 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 219 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_verify.c` | 890 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_verify.c` | 900 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | Integer Overflow | `src/openvpn/buffer.h` | 1110 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/buffer.h` | 1111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/console_builtin.c` | 70 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto.c` | 1381 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto_mbedtls.c` | 683 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto_mbedtls.c` | 699 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/cryptoapi.c` | 269 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/cryptoapi.c` | 310 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dco_linux.c` | 305 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 68 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 99 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 136 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/env_set.c` | 308 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 55 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 210 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 625 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 626 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 627 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/event.c` | 908 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/event.c` | 909 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/forward.c` | 844 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/forward.c` | 2059 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/init.c` | 433 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/init.c` | 1549 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 318 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 874 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 1161 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 1310 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 2873 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.h` | 246 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.c` | 331 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.h` | 132 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.h` | 133 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.h` | 134 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 108 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 134 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 140 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 182 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/networking_iproute2.c` | 424 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/networking_sitnl.c` | 451 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ntlm.c` | 223 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/occ.h` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/occ.h` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openssl_compat.h` | 676 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 302 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 310 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 311 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 312 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 313 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 314 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 460 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.c` | 4729 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 118 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 119 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 120 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 125 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 127 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 130 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 132 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 135 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 141 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 307 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 327 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 333 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 335 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 336 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 342 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 353 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 457 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 482 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 507 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 601 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 608 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/otime.c` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/otime.c` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/otime.h` | 117 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/otime.h` | 249 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/packet_id.h` | 132 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/packet_id.h` | 133 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/packet_id.h` | 134 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/pkcs11_openssl.c` | 170 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/pkcs11_openssl.c` | 247 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/platform.c` | 561 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/plugin.c` | 319 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/pool.c` | 626 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/push.c` | 778 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/reliable.h` | 80 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.c` | 2873 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.c` | 3913 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.c` | 3944 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 70 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 127 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 170 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 202 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 214 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 220 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 222 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 228 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 369 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/run_command.c` | 40 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/schedule.h` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/shaper.h` | 167 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/sig.c` | 251 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.c` | 493 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.c` | 1417 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.h` | 120 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.h` | 123 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.h` | 202 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 70 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 71 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 73 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 2310 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 2778 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 221 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 484 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 494 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 615 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 616 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_openssl.c` | 81 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_openssl.c` | 1751 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_openssl.h` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_verify_mbedtls.c` | 208 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.c` | 5882 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 162 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 175 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 178 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 222 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/win32.c` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/win32.c` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/xkey_common.h` | 170 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/xkey_helper.c` | 74 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/msica_arg.c` | 59 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/msica_arg.c` | 80 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/msica_arg.c` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/openvpnmsica.c` | 1008 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1041 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1100 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1159 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1174 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/validate.c` | 264 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/plugins/auth-pam/auth-pam.c` | 429 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/plugins/auth-pam/utils.c` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tapctl/error.c` | 26 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tapctl/tap.c` | 1310 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tapctl/tap.c` | 1311 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `1d8587cf80f5`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch:489`
- Scanner: gitleaks

```text
ENABLE_PKCS11H_TOKEN || REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch:489 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | safe-validation-generator | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| gitleaks | location | Supported | low | contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch:489 |
| gitleaks | secret_shape | Supported | low | Gitleaks rule `generic-api-key` detected a secret-like value. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 扫描器报告的漏洞位置（第489行）仅包含C预处理器指令和补丁上下文标记，没有任何类似密钥的字符串。这属于gitleaks的generic-api-key规则在解析diff/patch文件时产生的典型误报，可能是将补丁中的行号、偏移量或标识符误判为API密钥。 |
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
- Rationale: 扫描器报告的漏洞位置（第489行）仅包含C预处理器指令和补丁上下文标记，没有任何类似密钥的字符串。这属于gitleaks的generic-api-key规则在解析diff/patch文件时产生的典型误报，可能是将补丁中的行号、偏移量或标识符误判为API密钥。
- Risk adjustment: 建议将严重性从 Critical 降至 Negligible/Informational，此为典型的静态分析工具误报，不存在真实凭据泄露风险。

Review evidence chain:

- 第一轮判断: 扫描器报告的漏洞位置（第489行）仅包含C预处理器指令和补丁上下文标记，没有任何类似密钥的字符串。这属于gitleaks的generic-api-key规则在解析diff/patch文件时产生的典型误报，可能是将补丁中的行号、偏移量或标识符误判为API密钥。
- 第二轮质疑: 第一轮结论正确，但证据链可进一步强化。扫描器报告的漏洞位置（第489行）仅包含C预处理器指令和补丁上下文标记，没有任何类似密钥的字符串。这属于gitleaks的generic-api-key规则在解析diff/patch文件时产生的典型误报，可能是将补丁中的行号、偏移量或标识符误判为API密钥。
- 代码上下文第489行内容为 '#endif			/* ENABLE_PKCS11H_TOKEN || ENABLE_PKCS11H_CERTIFICATE */'，属于C语言条件编译结束标记，无任何密钥特征。
- 该文件位于 contrib/vcpkg-ports/pkcs11-helper/ 目录下，是一个第三方依赖的补丁文件，上下文显示的均为变量声明和宏定义的增删，不涉及硬编码凭据。
- gitleaks的 generic-api-key 规则基于熵值和正则匹配，在解析包含大量特殊符号和数字的 unified diff 格式时极易触发误报。
- 补丁文件中的行号（如 @@ -281,7 +496,6 @@）和代码标识符（如 _sz、token_id）可能被误判为高熵字符串。
- 该补丁文件在构建过程中使用，不会部署到生产环境，即使存在密钥泄露风险也极低。

Validation plan:

- 使用文本搜索工具（如 grep）检查该补丁文件是否包含高熵字符串或符合常见 API Key 格式的正则匹配项。
- 在本地代码库中运行 gitleaks 并获取其原始输出，确认其具体匹配到的字符串内容，验证是否为行号或代码标识符被误判。
- 手动检查补丁文件中所有被删除或添加的行，确认无任何硬编码凭据。

Possible false-positive conditions:

- gitleaks 将 diff 格式中的行号（如 @@ -281,7 +496,6 @@）或代码中的宏/变量名误识别为 Generic API Key。
- 补丁文件中的代码片段被扫描器脱离原始 C 语言上下文进行熵值计算，导致误报。
- 该文件为第三方依赖的补丁，非项目核心代码，且不包含任何敏感信息。
- gitleaks 将 diff 格式中的行号（如 @@ -281,7 +496,6 @@）或代码中的宏/变量名误识别为 Generic API Key。
- 补丁文件中的代码片段被扫描器脱离原始 C 语言上下文进行熵值计算，导致误报。
- 该文件为第三方依赖的补丁，非项目核心代码，且不包含任何敏感信息。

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

- 候选密钥位于 `contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch:489`。
- 验证工件仅保留脱敏片段和轮换检查步骤。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/1d8587cf80f5_secret_check.md`

Limitations:

- 离线模式无法判断凭据是否仍然有效。

### 2. C/C++ 不安全内存操作函数

- Finding ID: `1a8adb241689`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/auth_token.c:344`
- Scanner: rule-based-scanner

```text
strcpy(up->username, "");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/auth_token.c:344 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/auth_token.c:344 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | strcpy(up->username, "") 的源字符串是硬编码的空字符串常量，长度仅为1字节（含终止符），不会导致缓冲区溢出。up->username 在之前已作为参数传入 check_hmac_token，表明其指向有效内存，且通常缓冲区大小远大于1字节。扫描器规则未进行常量折叠分析，属于误报。 |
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
- Rationale: strcpy(up->username, "") 的源字符串是硬编码的空字符串常量，长度仅为1字节（含终止符），不会导致缓冲区溢出。up->username 在之前已作为参数传入 check_hmac_token，表明其指向有效内存，且通常缓冲区大小远大于1字节。扫描器规则未进行常量折叠分析，属于误报。
- Risk adjustment: 由 High 降为 Informational 或 None，该代码模式不存在缓冲区溢出风险

Review evidence chain:

- 第一轮判断: 虽然扫描器将 strcpy 识别为不安全内存操作函数，但此处 strcpy(up->username, "") 的源字符串是空字符串常量，其长度仅为1字节（包含结尾的 \0）。该操作只会向目标缓冲区写入一个空字节，不可能导致缓冲区溢出，属于典型的规则误报。
- 第二轮质疑: 第一轮结论正确。strcpy(up->username, "") 的源是空字符串常量，拷贝长度仅为1字节（含终止符），不会导致缓冲区溢出。此外，up->username 在上下文中被多次使用，且 check_hmac_token 调用已确保指针有效，不存在空指针解引用风险。扫描器规则未考虑常量折叠，属于误报。
- 扫描器命中第344行 strcpy 调用，归类为 buffer-overflow-c-unsafe
- 代码上下文显示源参数为字符串常量 ""，长度固定为1字节
- up->username 在第335行作为参数传入 check_hmac_token，表明指针已有效初始化
- 任何有效缓冲区（长度>=1）均可安全容纳1字节数据，无溢出可能

Validation plan:

- 代码审查：确认 up->username 指向的缓冲区长度至少为1字节（通常远大于1）
- 静态分析：使用支持常量折叠的SAST工具（如CodeQL）重新扫描，验证是否仍报出溢出警告

Possible false-positive conditions:

- strcpy 源为编译期常量空字符串，实际拷贝长度极小，不满足缓冲区溢出条件
- 扫描器规则未对源字符串长度进行常量分析，导致误报
- strcpy 源为编译期常量空字符串，实际拷贝长度极小，不满足缓冲区溢出条件
- 扫描器规则未对源字符串长度进行常量分析，导致误报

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

- 候选风险位于 `src/openvpn/auth_token.c:344`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/1a8adb241689_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 3. C/C++ 不安全内存操作函数

- Finding ID: `98bd1cec4499`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/crypto_openssl.c:709`
- Scanner: rule-based-scanner

```text
strcpy(mode_str, "-CBC");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_openssl.c:709 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/crypto_openssl.c:709 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | string_alloc 通常分配 strlen(input)+1 字节（包含 null 终止符）。第704行检查 strlen(mode_str) >= 4，确保连字符后至少有4个字符，因此 mode_str 指向的缓冲区至少有5字节（4字符+1 null）。strcpy(mode_str, "-CBC") 写入5字节（"-CBC" 加 null），正好在边界内，不会溢出。此外，orig_name 来自 EVP_CIPHER_name(cipher)，是 OpenSSL 内部常量，不可由攻击者控制，因此不存在外部输入导致的漏洞。 |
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
- Rationale: string_alloc 通常分配 strlen(input)+1 字节（包含 null 终止符）。第704行检查 strlen(mode_str) >= 4，确保连字符后至少有4个字符，因此 mode_str 指向的缓冲区至少有5字节（4字符+1 null）。strcpy(mode_str, "-CBC") 写入5字节（"-CBC" 加 null），正好在边界内，不会溢出。此外，orig_name 来自 EVP_CIPHER_name(cipher)，是 OpenSSL 内部常量，不可由攻击者控制，因此不存在外部输入导致的漏洞。
- Risk adjustment: 无风险，误报。

Review evidence chain:

- 第一轮判断: 第709行的 strcpy(mode_str, "-CBC") 将4个字节（含结尾'\0'）写入 mode_str 指向的缓冲区。虽然 name 是由 string_alloc 动态分配的，且 mode_str 指向 name 中的连字符位置，但第704行的检查仅确保 strlen(mode_str) >= 4，这意味着原缓冲区在连字符后仅保证有4个字节的空间。如果原字符串恰好是4个字节（如"-GCM"），替换为"-CBC"刚好填满，安全；但如果原字符串长度等于4且分配时未预留额外空间，或后续存在对 name 缓冲区越界写入的依赖，则存在边界溢出风险。由于无法确认 string_alloc 的精确分配策略，该不安全内存操作构成潜在缓冲区溢出。
- 第二轮质疑: 第一轮结论高估了风险。关键证据缺口：string_alloc 的实现未提供，但根据 OpenVPN 代码库惯例，string_alloc 通常分配 strlen(input)+1 字节（即包含 null 终止符）。第704行检查 strlen(mode_str) >= 4，这意味着连字符后的字符串长度至少为4，不包括 null 终止符。因此 mode_str 指向的缓冲区至少有5字节（4字符+1 null）。strcpy(mode_str, "-CBC") 写入5字节（"-CBC" 加 null），正好在边界内，不会溢出。此外，orig_name 来自 EVP_CIPHER_name(cipher)，是 OpenSSL 内部常量，不可由攻击者控制，因此不存在外部输入导致的漏洞。
- 第702行：name = string_alloc(translate_cipher_name_to_openvpn(orig_name), NULL) — 假设 string_alloc 分配 strlen(输入)+1 字节，这是标准做法。
- 第703行：mode_str = strrchr(name, '-') — 指向连字符位置。
- 第704行：if (!mode_str || strlen(mode_str) < 4) — 确保连字符后至少有4个字符，即缓冲区至少有5字节（4字符+1 null）。
- 第709行：strcpy(mode_str, "-CBC") — 写入5字节（"-CBC" 加 null），正好在已保证的5字节空间内，无溢出。
- orig_name 来自 EVP_CIPHER_name(cipher)，是 OpenSSL 内部常量，不可由攻击者控制，因此不存在外部输入导致的漏洞。

Validation plan:

- 检查 string_alloc 实现，确认其分配大小为 strlen(input)+1。
- 构造单元测试，传入各种 cipher 名称（如 "AES-128-GCM"），使用 ASan 运行，确认无堆溢出。

Possible false-positive conditions:

- string_alloc 通常分配足够空间（包括 null 终止符），因此 strcpy 不会溢出。
- orig_name 来自 OpenSSL 内部常量，不受外部输入影响，因此不存在注入风险。
- 第一轮结论忽略了 strlen(mode_str) 不包括 null 终止符，而 strcpy 写入的 null 终止符正好占用已分配的空间。
- string_alloc 通常分配足够空间（包括 null 终止符），因此 strcpy 不会溢出。
- orig_name 来自 OpenSSL 内部常量，不受外部输入影响，因此不存在注入风险。
- 第一轮结论忽略了 strlen(mode_str) 不包括 null 终止符，而 strcpy 写入的 null 终止符正好占用已分配的空间。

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

- 候选风险位于 `src/openvpn/crypto_openssl.c:709`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/98bd1cec4499_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 4. C/C++ 不安全内存操作函数

- Finding ID: `d0b1c4ae1e2e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/env_set.c:310`
- Scanner: rule-based-scanner

```text
strcpy(tmpname, name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/env_set.c:310 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/env_set.c:310 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/env_set.c:310`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/d0b1c4ae1e2e_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 5. C/C++ 不安全内存操作函数

- Finding ID: `209b274a47fb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/init.c:762`
- Scanner: rule-based-scanner

```text
strcpy(up.username, "Please insert your cryptographic token"); /* put the high-level message in up.username */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:762 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/init.c:762 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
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

- 候选风险位于 `src/openvpn/init.c:762`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/209b274a47fb_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 6. C/C++ 不安全内存操作函数

- Finding ID: `ce72a722136b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/init.c:1670`
- Scanner: rule-based-scanner

```text
getsockname(c->c2.link_socket->sd, &local.addr.sa, &sa_len);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:1670 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/init.c:1670 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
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

- 候选风险位于 `src/openvpn/init.c:1670`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/ce72a722136b_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 7. C/C++ 不安全内存操作函数

- Finding ID: `e45fb97b3394`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/manage.c:1901`
- Scanner: rule-based-scanner

```text
if (!getsockname(man->connection.sd_top, (struct sockaddr *) &addr, &addrlen))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:1901 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:1901 |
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

- 候选风险位于 `src/openvpn/manage.c:1901`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/e45fb97b3394_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 8. C/C++ 不安全内存操作函数

- Finding ID: `5ddf85ba09bf`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/manage.c:2219`
- Scanner: rule-based-scanner

```text
strcpy(up.username, "tunmethod");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:2219 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:2219 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/manage.c:2219`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/5ddf85ba09bf_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 9. C/C++ 不安全内存操作函数

- Finding ID: `e3c8426eaee9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/misc.c:186`
- Scanner: rule-based-scanner

```text
strcpy(up->password, "ok");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/misc.c:186 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/misc.c:186 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/misc.c:186`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/e3c8426eaee9_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 10. C/C++ 不安全内存操作函数

- Finding ID: `599d548bbf06`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/mstats.c:102`
- Scanner: rule-based-scanner

```text
strcpy(mmap_fn, fn);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mstats.c:102 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mstats.c:102 |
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

- 候选风险位于 `src/openvpn/mstats.c:102`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/599d548bbf06_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 11. C/C++ 不安全内存操作函数

- Finding ID: `0807a6aae4e1`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/mudp.c:341`
- Scanner: rule-based-scanner

```text
strcat(buf, "SR/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mudp.c:341 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mudp.c:341 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/mudp.c:341`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/0807a6aae4e1_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 12. C/C++ 不安全内存操作函数

- Finding ID: `bd5ba15a0fd7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/mudp.c:345`
- Scanner: rule-based-scanner

```text
strcat(buf, "SW/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mudp.c:345 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mudp.c:345 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/mudp.c:345`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/bd5ba15a0fd7_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 13. C/C++ 不安全内存操作函数

- Finding ID: `991cea440e7c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/mudp.c:349`
- Scanner: rule-based-scanner

```text
strcat(buf, "TR/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mudp.c:349 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mudp.c:349 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/mudp.c:349`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/991cea440e7c_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 14. C/C++ 不安全内存操作函数

- Finding ID: `879257d7f70f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/mudp.c:353`
- Scanner: rule-based-scanner

```text
strcat(buf, "TW/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mudp.c:353 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mudp.c:353 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/mudp.c:353`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/879257d7f70f_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 15. C/C++ 不安全内存操作函数

- Finding ID: `8a371687be54`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/mudp.c:357`
- Scanner: rule-based-scanner

```text
strcat(buf, "FC/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mudp.c:357 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mudp.c:357 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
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

- 候选风险位于 `src/openvpn/mudp.c:357`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/openvpn/validation/8a371687be54_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 16. C/C++ 不安全内存操作函数

- Finding ID: `1d57668bd76d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/networking_iproute2.c:437`
- Scanner: rule-based-scanner

```text
strcpy(best_iface, name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_iproute2.c:437 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/networking_iproute2.c:437 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. C/C++ 不安全内存操作函数

- Finding ID: `3c6d171ec9da`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/networking_sitnl.c:206`
- Scanner: rule-based-scanner

```text
if (getsockname(fd, (struct sockaddr *)&local, &addr_len) < 0)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_sitnl.c:206 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/networking_sitnl.c:206 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. C/C++ 不安全内存操作函数

- Finding ID: `eca358c022f3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/networking_sitnl.c:208`
- Scanner: rule-based-scanner

```text
msg(M_WARN | M_ERRNO, "%s: cannot getsockname", __func__);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_sitnl.c:208 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/networking_sitnl.c:208 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. C/C++ 不安全内存操作函数

- Finding ID: `50b801ae3545`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ntlm.c:290`
- Scanner: rule-based-scanner

```text
strcpy(userdomain, username);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ntlm.c:290 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ntlm.c:290 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. C/C++ 不安全内存操作函数

- Finding ID: `35427788255b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ntlm.c:294`
- Scanner: rule-based-scanner

```text
strcat(userdomain, domain);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ntlm.c:294 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ntlm.c:294 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. C/C++ 不安全内存操作函数

- Finding ID: `db138343cc5c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ntlm.c:393`
- Scanner: rule-based-scanner

```text
strcpy((char *)phase3, "NTLMSSP\0");      /* signature */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ntlm.c:393 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ntlm.c:393 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. C/C++ 不安全内存操作函数

- Finding ID: `f56a3c6116ee`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/options.c:5136`
- Scanner: rule-based-scanner

```text
strcat(line, "\n");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.c:5136 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.c:5136 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. C/C++ 不安全内存操作函数

- Finding ID: `52865a5e51c1`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ps.c:350`
- Scanner: rule-based-scanner

```text
&& !getsockname(cp->sd, (struct sockaddr *) &to.addr.sa, &dlen))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ps.c:350 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ps.c:350 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. C/C++ 不安全内存操作函数

- Finding ID: `0300d0a86706`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/route.c:3233`
- Scanner: rule-based-scanner

```text
strcpy(rgi->iface, "android-gw");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3233 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.c:3233 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. C/C++ 不安全内存操作函数

- Finding ID: `657f8e430998`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/route.c:3254`
- Scanner: rule-based-scanner

```text
strcpy(rgi6->iface, "android-gw");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3254 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.c:3254 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. C/C++ 不安全内存操作函数

- Finding ID: `aacb6b645acc`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:844`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_SNDBUF, (void *) &val, &len) == 0
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:844 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.c:844 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. C/C++ 不安全内存操作函数

- Finding ID: `a6cddc6bbcfb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:872`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_RCVBUF, (void *) &val, &len) == 0
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:872 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.c:872 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. C/C++ 不安全内存操作函数

- Finding ID: `8b00531d050e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:1513`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_ERROR, (void *) &val, &len) == 0
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:1513 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.c:1513 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. C/C++ 不安全内存操作函数

- Finding ID: `4574bd79c706`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:4051`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_PEERCRED, &peercred, &so_len) == -1)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:4051 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.c:4051 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. C/C++ 不安全内存操作函数

- Finding ID: `e360ce406fb9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socks.c:440`
- Scanner: rule-based-scanner

```text
service = getservbyname(servname, NULL);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socks.c:440 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socks.c:440 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. C/C++ 不安全内存操作函数

- Finding ID: `66b0061682d6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ssl_mbedtls.c:1537`
- Scanner: rule-based-scanner

```text
sprintf( mbedtls_version, "mbed TLS %d.%d.%d",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_mbedtls.c:1537 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_mbedtls.c:1537 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. 疑似硬编码密钥或口令

- Finding ID: `4752cac720b8`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ssl_openssl.c:593`
- Scanner: rule-based-scanner

```text
token = "prime256v1";
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.c:593 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_openssl.c:593 |
| rule-based-scanner | secret_shape | Supported | low | 规则 `hardcoded-secret-generic` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| rule-based-scanner | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. C/C++ 不安全内存操作函数

- Finding ID: `e6392f32d8f8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/status.c:248`
- Scanner: rule-based-scanner

```text
strcat(buf, "\n");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/status.c:248 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/status.c:248 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. C/C++ 不安全内存操作函数

- Finding ID: `0805e645aa93`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/tun.c:3373`
- Scanner: rule-based-scanner

```text
if (getsockopt(fd, SYSPROTO_CONTROL, UTUN_OPT_IFNAME, utunname, &utunname_len))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.c:3373 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.c:3373 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. C/C++ 不安全内存操作函数

- Finding ID: `7814516be9a6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/win32.c:921`
- Scanner: rule-based-scanner

```text
strcpy(p, e->string);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:921 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/win32.c:921 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. C/C++ 不安全内存操作函数

- Finding ID: `33cc33aa6685`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/win32.c:934`
- Scanner: rule-based-scanner

```text
strcpy( p, force_path );
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:934 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/win32.c:934 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. C/C++ 不安全内存操作函数

- Finding ID: `b7e532b11daf`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/win32.c:979`
- Scanner: rule-based-scanner

```text
strcpy(work, arg);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:979 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/win32.c:979 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. C/C++ 不安全内存操作函数

- Finding ID: `b0570e68a1d7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/plugins/auth-pam/auth-pam.c:345`
- Scanner: rule-based-scanner

```text
strcpy(up->password, tmp); /* tmp is guaranteed to fit in up->password */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/auth-pam.c:345 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/plugins/auth-pam/auth-pam.c:345 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. C/C++ 不安全内存操作函数

- Finding ID: `a1ab8eee092c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/plugins/auth-pam/utils.c:83`
- Scanner: rule-based-scanner

```text
strcat(temp, replacewith);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/utils.c:83 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/plugins/auth-pam/utils.c:83 |
| rule-based-scanner | unsafe_api | Supported | low | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `92e60cd866d8`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:16`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `faf0794cc68c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:30`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:30 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:30 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `efb731612dc7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:52`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:52 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `4ff95ffb1929`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:55`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:55 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:55 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `7bcb32052e9e`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:61`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:61 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `37057d0385be`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:67`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:67 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9077786d0ed8`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:75`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:75 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:75 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `b499ccd715dc`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:94`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:94 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `344b2986a8ea`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:154`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:154 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:154 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `4b75e3e4ae85`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:181`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:181 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:181 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `77e2ff58a715`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:230`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:230 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:230 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `2064370c441b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:252`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:252 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:252 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `059ac4e1e7a5`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:253`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:253 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:253 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0c590c09de4d`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:259`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:259 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:259 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `cbebcf7173ef`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:265`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:265 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:265 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9346ed697352`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:272`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:272 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:272 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3c4a80cfe30d`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:279`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:279 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:279 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `90af6d2db5b6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:319`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:319 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:319 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `26d2c6f88f91`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/build.yaml:350`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/build.yaml:350 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/build.yaml:350 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ef8ad7645830`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/coverity-scan.yml:13`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/coverity-scan.yml:13 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/coverity-scan.yml:13 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9badfe8420ff`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/coverity-scan.yml:25`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/coverity-scan.yml:25 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/coverity-scan.yml:25 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `eb5ad52237b1`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/coverity-scan.yml:65`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/coverity-scan.yml:65 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/coverity-scan.yml:65 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `deca6889c8e2`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/options_util.c:50`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/options_util.c:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/options_util.c:50 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `f8b8bb4379c6`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/options_util.c:83`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/options_util.c:83 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/options_util.c:83 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `2a15a8f1db1d`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_mbedtls.c:320`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_mbedtls.c:320 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：read(read)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_mbedtls.c:320 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `3868dea42f45`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_mbedtls.c:329`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_mbedtls.c:329 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：read(read)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_mbedtls.c:329 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `8efd70a07109`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:102`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:102 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_ncp.c:102 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `69ee8b8f9d43`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:176`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:176 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_ncp.c:176 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `2b9872d34b98`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:212`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:212 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_ncp.c:212 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `4a0337a8e29e`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:219`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:219 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_ncp.c:219 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `136d0306714c`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_verify.c:890`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_verify.c:890 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_verify.c:890 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `a79c674e18cf`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_verify.c:900`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_verify.c:900 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | src/openvpn/ssl_verify.c:900 |
| semgrep | risky_sink | Supported | low | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. 整数运算可能溢出

- Finding ID: `47512eeb0edd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/buffer.h:1110`
- Scanner: rule-based-scanner

```text
int size;                /* current number of entries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/buffer.h:1110 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/buffer.h:1110 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. 整数运算可能溢出

- Finding ID: `16a6eae4fdbf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/buffer.h:1111`
- Scanner: rule-based-scanner

```text
int max_size;            /* maximum size list should grow to */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/buffer.h:1111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/buffer.h:1111 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. 整数运算可能溢出

- Finding ID: `87713a90dfab`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/console_builtin.c:70`
- Scanner: rule-based-scanner

```text
int orig_stderr = get_orig_stderr(); /* guaranteed to be always valid */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/console_builtin.c:70 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/console_builtin.c:70 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. 整数运算可能溢出

- Finding ID: `ee08d6e48043`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto.c:1381`
- Scanner: rule-based-scanner

```text
int nbits = nkeys * sizeof(struct key) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto.c:1381 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/crypto.c:1381 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. 整数运算可能溢出

- Finding ID: `93af565e8de2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto_mbedtls.c:683`
- Scanner: rule-based-scanner

```text
size_t s_dst_len = *dst_len;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_mbedtls.c:683 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/crypto_mbedtls.c:683 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. 整数运算可能溢出

- Finding ID: `b118a2d6d307`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto_mbedtls.c:699`
- Scanner: rule-based-scanner

```text
size_t s_dst_len = *dst_len;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_mbedtls.c:699 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/crypto_mbedtls.c:699 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. 整数运算可能溢出

- Finding ID: `7f80c5dadf88`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/cryptoapi.c:269`
- Scanner: rule-based-scanner

```text
int derlen = ecdsa_bin2der(sig, (int) len, *siglen);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/cryptoapi.c:269 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/cryptoapi.c:269 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. 整数运算可能溢出

- Finding ID: `2abbf277904a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/cryptoapi.c:310`
- Scanner: rule-based-scanner

```text
int saltlen = tbslen; /* digest size by default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/cryptoapi.c:310 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/cryptoapi.c:310 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. 整数运算可能溢出

- Finding ID: `88efe04b6910`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dco_linux.c:305`
- Scanner: rule-based-scanner

```text
int ack_len = sizeof(*nlh) + sizeof(int) + sizeof(*nlh);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dco_linux.c:305 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/dco_linux.c:305 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. 整数运算可能溢出

- Finding ID: `242e7e9c6357`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:68`
- Scanner: rule-based-scanner

```text
const int len = p[i+1]; /* get option length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:68 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/dhcp.c:68 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. 整数运算可能溢出

- Finding ID: `9fcc5758c39e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:99`
- Scanner: rule-based-scanner

```text
const int len = p[i+1]; /* get option length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:99 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/dhcp.c:99 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. 整数运算可能溢出

- Finding ID: `9e58708d547c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:111`
- Scanner: rule-based-scanner

```text
const int owlen = len + 2;        /* len of data to overwrite */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/dhcp.c:111 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. 整数运算可能溢出

- Finding ID: `b875141fbefe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:136`
- Scanner: rule-based-scanner

```text
const int len = p[i+1]; /* get option length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:136 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/dhcp.c:136 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. 整数运算可能溢出

- Finding ID: `b03cf4b4a19f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/env_set.c:308`
- Scanner: rule-based-scanner

```text
const size_t tmpname_len = strlen(name) + 5; /* 3 digits counter max */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/env_set.c:308 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/env_set.c:308 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. 整数运算可能溢出

- Finding ID: `13fc16d1c3c5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:52`
- Scanner: rule-based-scanner

```text
unsigned int x_debug_level; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:52 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:52 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. 整数运算可能溢出

- Finding ID: `17f869cfea04`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:55`
- Scanner: rule-based-scanner

```text
static int mute_cutoff;     /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:55 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:55 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. 整数运算可能溢出

- Finding ID: `b820ae48de67`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:56`
- Scanner: rule-based-scanner

```text
static int mute_count;      /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:56 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. 整数运算可能溢出

- Finding ID: `4e2c60113c35`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:57`
- Scanner: rule-based-scanner

```text
static int mute_category;   /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:57 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. 整数运算可能溢出

- Finding ID: `616aa1b4f6d8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:210`
- Scanner: rule-based-scanner

```text
int x_msg_line_num; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:210 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:210 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. 整数运算可能溢出

- Finding ID: `19ef525433be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:625`
- Scanner: rule-based-scanner

```text
unsigned int x_cs_info_level;    /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:625 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:625 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. 整数运算可能溢出

- Finding ID: `dfc189f72704`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:626`
- Scanner: rule-based-scanner

```text
unsigned int x_cs_verbose_level; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:626 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:626 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. 整数运算可能溢出

- Finding ID: `1427d9399aae`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:627`
- Scanner: rule-based-scanner

```text
unsigned int x_cs_err_delay_ms;  /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:627 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/error.c:627 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 94. 整数运算可能溢出

- Finding ID: `aa4f876f5b18`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/event.c:908`
- Scanner: rule-based-scanner

```text
int maxfd;  /* largest fd seen so far, always < capacity */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/event.c:908 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/event.c:908 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 95. 整数运算可能溢出

- Finding ID: `d3e757a9b116`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/event.c:909`
- Scanner: rule-based-scanner

```text
int capacity; /* fixed largest fd + 1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/event.c:909 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/event.c:909 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 96. 整数运算可能溢出

- Finding ID: `cac74d279e0d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/forward.c:844`
- Scanner: rule-based-scanner

```text
const int update_interval = 10; /* seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/forward.c:844 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/forward.c:844 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 97. 整数运算可能溢出

- Finding ID: `dad4ad0f12d4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/forward.c:2059`
- Scanner: rule-based-scanner

```text
static int dco_shift = DCO_SHIFT;    /* Event from DCO linux kernel module */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/forward.c:2059 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/forward.c:2059 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 98. 整数运算可能溢出

- Finding ID: `068836b21b0d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/init.c:433`
- Scanner: rule-based-scanner

```text
int ce_changed = true; /* presume the connection entry will be changed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:433 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/init.c:433 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 99. 整数运算可能溢出

- Finding ID: `0a67b31f8a0a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/init.c:1549`
- Scanner: rule-based-scanner

```text
int metric = -1;            /* no metric set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:1549 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/init.c:1549 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 100. 整数运算可能溢出

- Finding ID: `b116b008d862`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:318`
- Scanner: rule-based-scanner

```text
static int recursive_level = 0; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:318 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:318 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 101. 整数运算可能溢出

- Finding ID: `a9ee49bbe313`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:874`
- Scanner: rule-based-scanner

```text
unsigned int count = (*man->persist.callback.remote_entry_count)(man->persist.callback.arg);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:874 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:874 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 102. 整数运算可能溢出

- Finding ID: `2499a1fd2184`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:1161`
- Scanner: rule-based-scanner

```text
const int nclients = (*man->persist.callback.n_clients)(man->persist.callback.arg);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:1161 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:1161 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 103. 整数运算可能溢出

- Finding ID: `ea3950f026e3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:1310`
- Scanner: rule-based-scanner

```text
int fd = (*man->persist.callback.network_change)
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:1310 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:1310 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 104. 整数运算可能溢出

- Finding ID: `474aca45a1fc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:2873`
- Scanner: rule-based-scanner

```text
const int nclients = (*man->persist.callback.n_clients)(man->persist.callback.arg);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:2873 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.c:2873 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 105. 整数运算可能溢出

- Finding ID: `588bc15dc5c2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.h:246`
- Scanner: rule-based-scanner

```text
unsigned int flags; /* MF_x flags */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.h:246 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/manage.h:246 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 106. 整数运算可能溢出

- Finding ID: `d6088dcc1e75`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.c:331`
- Scanner: rule-based-scanner

```text
int byte = sizeof(ma->v6.addr) - 1;     /* rightmost byte in address */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mroute.c:331 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mroute.c:331 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 107. 整数运算可能溢出

- Finding ID: `de9bad4b0fdd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.h:132`
- Scanner: rule-based-scanner

```text
unsigned int cache_generation; /* incremented when route added */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mroute.h:132 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mroute.h:132 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 108. 整数运算可能溢出

- Finding ID: `e00f81c1ecb9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.h:133`
- Scanner: rule-based-scanner

```text
int ageable_ttl_secs;        /* host route cache entry time-to-live*/
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mroute.h:133 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mroute.h:133 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 109. 整数运算可能溢出

- Finding ID: `521a33e9e006`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.h:134`
- Scanner: rule-based-scanner

```text
int n_net_len;               /* length of net_len array */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mroute.h:134 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/mroute.h:134 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 110. 整数运算可能溢出

- Finding ID: `6b4179b008dc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:108`
- Scanner: rule-based-scanner

```text
int route_count;           /* number of routes (including cached routes) owned by this instance */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:108 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/multi.h:108 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 111. 整数运算可能溢出

- Finding ID: `7d3f803d81f4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:134`
- Scanner: rule-based-scanner

```text
int n_clients_delta; /* added to multi_context.n_clients when instance is closed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:134 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/multi.h:134 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 112. 整数运算可能溢出

- Finding ID: `7cb3a1a81bf1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:140`
- Scanner: rule-based-scanner

```text
int inotify_watch; /* watch descriptor for acf */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:140 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/multi.h:140 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 113. 整数运算可能溢出

- Finding ID: `8c17c09063e0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:182`
- Scanner: rule-based-scanner

```text
int n_clients; /* current number of authenticated clients */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:182 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/multi.h:182 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 114. 整数运算可能溢出

- Finding ID: `e98fef0ff16f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/networking_iproute2.c:424`
- Scanner: rule-based-scanner

```text
const int np = sscanf(line, "%15s\t%x\t%x\t%x\t%*s\t%*s\t%d\t%x",
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_iproute2.c:424 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/networking_iproute2.c:424 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 115. 整数运算可能溢出

- Finding ID: `fb5d8a0fc335`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/networking_sitnl.c:451`
- Scanner: rule-based-scanner

```text
int len = n->nlmsg_len - NLMSG_LENGTH(sizeof(*r));
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_sitnl.c:451 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/networking_sitnl.c:451 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 116. 整数运算可能溢出

- Finding ID: `209a69ca2f3e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ntlm.c:223`
- Scanner: rule-based-scanner

```text
int phase3_bufpos = 0x40;     /* offset to next security buffer data to be added */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ntlm.c:223 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ntlm.c:223 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 117. 整数运算可能溢出

- Finding ID: `c66113eb73b0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/occ.h:75`
- Scanner: rule-based-scanner

```text
int op;                     /* OCC opcode to send to peer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/occ.h:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/occ.h:75 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 118. 整数运算可能溢出

- Finding ID: `4502ae7f9b35`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/occ.h:76`
- Scanner: rule-based-scanner

```text
int delta;                  /* determine packet size to send by using
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/occ.h:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/occ.h:76 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 119. 整数运算可能溢出

- Finding ID: `b55119741495`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openssl_compat.h:676`
- Scanner: rule-based-scanner

```text
long sslopt = SSL_OP_NO_SSLv2 | SSL_OP_NO_SSLv3; /* Never do < TLS 1.0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openssl_compat.h:676 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openssl_compat.h:676 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 120. 整数运算可能溢出

- Finding ID: `d32cc5a3291d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:302`
- Scanner: rule-based-scanner

```text
int occ_op;                 /* INIT to -1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:302 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:302 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 121. 整数运算可能溢出

- Finding ID: `54df6b32fc45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:310`
- Scanner: rule-based-scanner

```text
int original_recv_size;     /* temporary */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:310 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:310 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 122. 整数运算可能溢出

- Finding ID: `efbc2f9b83d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:311`
- Scanner: rule-based-scanner

```text
int max_recv_size_local;    /* max packet size received */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:311 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:311 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 123. 整数运算可能溢出

- Finding ID: `f4f2bd0ee5d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:312`
- Scanner: rule-based-scanner

```text
int max_recv_size_remote;   /* max packet size received by remote */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:312 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:312 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 124. 整数运算可能溢出

- Finding ID: `6a336fde4607`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:313`
- Scanner: rule-based-scanner

```text
int max_send_size_local;    /* max packet size sent */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:313 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:313 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 125. 整数运算可能溢出

- Finding ID: `29cf1bf5e834`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:314`
- Scanner: rule-based-scanner

```text
int max_send_size_remote;   /* max packet size sent by remote */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:314 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:314 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 126. 整数运算可能溢出

- Finding ID: `f39f2ce239d8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:460`
- Scanner: rule-based-scanner

```text
int inotify_fd; /* descriptor for monitoring file changes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:460 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/openvpn.h:460 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 127. 整数运算可能溢出

- Finding ID: `80f43b19b94d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.c:4729`
- Scanner: rule-based-scanner

```text
static int global_auth_retry; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.c:4729 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.c:4729 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 128. 整数运算可能溢出

- Finding ID: `a9cb651ce888`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:118`
- Scanner: rule-based-scanner

```text
int tun_mtu;         /* MTU of tun device */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:118 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:118 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 129. 整数运算可能溢出

- Finding ID: `c000f0439350`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:119`
- Scanner: rule-based-scanner

```text
int occ_mtu;         /* if non-null, this is the MTU we announce to peers in OCC */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:119 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:119 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 130. 整数运算可能溢出

- Finding ID: `cb2a5c081235`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:120`
- Scanner: rule-based-scanner

```text
int tun_mtu_max;     /* maximum MTU that can be pushed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:120 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:120 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 131. 整数运算可能溢出

- Finding ID: `54f22410a4da`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:125`
- Scanner: rule-based-scanner

```text
int link_mtu;        /* MTU of device over which tunnel packets pass via TCP/UDP */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:125 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:125 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 132. 整数运算可能溢出

- Finding ID: `fc81097cdda7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:127`
- Scanner: rule-based-scanner

```text
int tls_mtu;         /* Maximum MTU for the control channel messages */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:127 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:127 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 133. 整数运算可能溢出

- Finding ID: `4f2aad1a6a77`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:130`
- Scanner: rule-based-scanner

```text
int mtu_discover_type; /* used if OS supports setting Path MTU discovery options on socket */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:130 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:130 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 134. 整数运算可能溢出

- Finding ID: `a0520ff41733`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:132`
- Scanner: rule-based-scanner

```text
int fragment;        /* internal fragmentation size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:132 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:132 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 135. 整数运算可能溢出

- Finding ID: `c14cc2539fee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:135`
- Scanner: rule-based-scanner

```text
int mssfix;          /* Upper bound on TCP MSS */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:135 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:135 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 136. 整数运算可能溢出

- Finding ID: `12ba873c4d5b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:141`
- Scanner: rule-based-scanner

```text
int explicit_exit_notification; /* Explicitly tell peer when we are exiting via OCC_EXIT or [RESTART] message */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:141 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:141 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 137. 整数运算可能溢出

- Finding ID: `ff8f828a8350`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:307`
- Scanner: rule-based-scanner

```text
int topology; /* one of the TOP_x values from proto.h */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:307 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:307 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 138. 整数运算可能溢出

- Finding ID: `e0ddd0d1aca2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:327`
- Scanner: rule-based-scanner

```text
int keepalive_ping;         /* a proxy for ping/ping-restart */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:327 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:327 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 139. 整数运算可能溢出

- Finding ID: `3e501325a7ef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:333`
- Scanner: rule-based-scanner

```text
int session_timeout;        /* Force-kill session after n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:333 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:333 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 140. 整数运算可能溢出

- Finding ID: `5dd709ab6cdf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:335`
- Scanner: rule-based-scanner

```text
int ping_send_timeout;      /* Send a TCP/UDP ping to remote every n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:335 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:335 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 141. 整数运算可能溢出

- Finding ID: `ae3b139ba50c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:336`
- Scanner: rule-based-scanner

```text
int ping_rec_timeout;       /* Expect a TCP/UDP ping from remote at least once every n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:336 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:336 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 142. 整数运算可能溢出

- Finding ID: `de6dce29312e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:342`
- Scanner: rule-based-scanner

```text
int ping_rec_timeout_action; /* What action to take on ping_rec_timeout (exit or restart)? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:342 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:342 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 143. 整数运算可能溢出

- Finding ID: `ba807fa48981`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:353`
- Scanner: rule-based-scanner

```text
int resolve_retry_seconds;  /* If hostname resolve fails, retry for n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:353 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:353 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 144. 整数运算可能溢出

- Finding ID: `c287563e71bb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:457`
- Scanner: rule-based-scanner

```text
unsigned int server_netbits_ipv6;                   /* IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:457 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:457 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 145. 整数运算可能溢出

- Finding ID: `7e9e7cbc41ba`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:482`
- Scanner: rule-based-scanner

```text
int ifconfig_ipv6_pool_netbits;                     /* IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:482 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:482 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 146. 整数运算可能溢出

- Finding ID: `45d2adcec6d1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:507`
- Scanner: rule-based-scanner

```text
int push_ifconfig_ipv6_netbits;                     /* IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:507 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:507 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 147. 整数运算可能溢出

- Finding ID: `527fe78e1c38`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:601`
- Scanner: rule-based-scanner

```text
int ns_cert_type; /* set to 0, NS_CERT_CHECK_SERVER, or NS_CERT_CHECK_CLIENT */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:601 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:601 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 148. 整数运算可能溢出

- Finding ID: `34590dc5c50c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:608`
- Scanner: rule-based-scanner

```text
unsigned int ssl_flags; /* set to SSLF_x flags from ssl.h */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:608 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/options.h:608 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 149. 整数运算可能溢出

- Finding ID: `92dc0d870e6c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/otime.c:47`
- Scanner: rule-based-scanner

```text
const int forward_threshold = 86400; /* threshold at which to dampen forward jumps */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/otime.c:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/otime.c:47 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 150. 整数运算可能溢出

- Finding ID: `85fff8548081`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/otime.c:48`
- Scanner: rule-based-scanner

```text
const int backward_trigger  = 10;  /* backward jump must be >= this many seconds before we adjust */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/otime.c:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/otime.c:48 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 151. 整数运算可能溢出

- Finding ID: `b4cfb94a743b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/otime.h:117`
- Scanner: rule-based-scanner

```text
const int max_usec = max_seconds * 1000000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/otime.h:117 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/otime.h:117 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 152. 整数运算可能溢出

- Finding ID: `4bc24980a95c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/otime.h:249`
- Scanner: rule-based-scanner

```text
const int delta = tv_subtract(t1, t2, TV_WITHIN_SIGMA_MAX_SEC); /* sigma should be less than 10 minutes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/otime.h:249 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/otime.h:249 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 153. 整数运算可能溢出

- Finding ID: `5aafdb54706b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/packet_id.h:132`
- Scanner: rule-based-scanner

```text
int seq_backtrack;        /* set from --replay-window */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/packet_id.h:132 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/packet_id.h:132 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 154. 整数运算可能溢出

- Finding ID: `98b445adc4c9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/packet_id.h:133`
- Scanner: rule-based-scanner

```text
int time_backtrack;       /* set from --replay-window */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/packet_id.h:133 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/packet_id.h:133 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 155. 整数运算可能溢出

- Finding ID: `be1747a4603e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/packet_id.h:134`
- Scanner: rule-based-scanner

```text
int max_backtrack_stat;   /* maximum backtrack seen so far */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/packet_id.h:134 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/packet_id.h:134 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 156. 整数运算可能溢出

- Finding ID: `000c7fe7a42d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/pkcs11_openssl.c:170`
- Scanner: rule-based-scanner

```text
size_t siglen_max = *siglen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/pkcs11_openssl.c:170 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/pkcs11_openssl.c:170 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 157. 整数运算可能溢出

- Finding ID: `63bbeafc6dca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/pkcs11_openssl.c:247`
- Scanner: rule-based-scanner

```text
int derlen = ecdsa_bin2der(sig, (int) *siglen, siglen_max);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/pkcs11_openssl.c:247 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/pkcs11_openssl.c:247 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 158. 整数运算可能溢出

- Finding ID: `f7b0086e76da`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/platform.c:561`
- Scanner: rule-based-scanner

```text
const int max_prefix_len = sizeof(fname) - (sizeof(PACKAGE) + 7 + (2 * 8));
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/platform.c:561 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/platform.c:561 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 159. 整数运算可能溢出

- Finding ID: `9205f0e0e47e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/plugin.c:319`
- Scanner: rule-based-scanner

```text
const int plugin_needs_version = (*p->min_version_required)();
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/plugin.c:319 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/plugin.c:319 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 160. 整数运算可能溢出

- Finding ID: `2d05db89ec94`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/pool.c:626`
- Scanner: rule-based-scanner

```text
int c = *BSTR(&in);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/pool.c:626 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/pool.c:626 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 161. 整数运算可能溢出

- Finding ID: `3598f70f1201`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/push.c:778`
- Scanner: rule-based-scanner

```text
const int extra = 84; /* extra space for possible trailing ifconfig and push-continuation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/push.c:778 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/push.c:778 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 162. 整数运算可能溢出

- Finding ID: `6ed2f619ceae`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/reliable.h:80`
- Scanner: rule-based-scanner

```text
size_t n_acks;  /* Number of acks received for packets with higher PID.
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/reliable.h:80 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/reliable.h:80 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 163. 整数运算可能溢出

- Finding ID: `9e0b227c4f65`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.c:2873`
- Scanner: rule-based-scanner

```text
const unsigned int forward_metric_limit = 2048; /* iteratively retry higher metrics up to this limit */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:2873 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.c:2873 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 164. 整数运算可能溢出

- Finding ID: `c51dd422b323`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.c:3913`
- Scanner: rule-based-scanner

```text
const int addrlen = sizeof(in_addr_t) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3913 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.c:3913 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 165. 整数运算可能溢出

- Finding ID: `842e522e2d89`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.c:3944`
- Scanner: rule-based-scanner

```text
const int addrlen = sizeof(in_addr_t) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3944 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.c:3944 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 166. 整数运算可能溢出

- Finding ID: `1115d5afbbe8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:70`
- Scanner: rule-based-scanner

```text
int remote_host_local; /* TLA_x value */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:70 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:70 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 167. 整数运算可能溢出

- Finding ID: `7826a1028330`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:94`
- Scanner: rule-based-scanner

```text
unsigned int flags; /* RG_x flags */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:94 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 168. 整数运算可能溢出

- Finding ID: `9ade3b22b7a7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:107`
- Scanner: rule-based-scanner

```text
unsigned int flags;         /* RG_x flags, see route_option-list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:107 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 169. 整数运算可能溢出

- Finding ID: `bc31cfefa229`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:127`
- Scanner: rule-based-scanner

```text
unsigned int flags;                         /* RT_ flags, see route_ipv4 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:127 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:127 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 170. 整数运算可能溢出

- Finding ID: `40bc320e1767`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:170`
- Scanner: rule-based-scanner

```text
int n_addrs; /* len of addrs, may be 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:170 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:170 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 171. 整数运算可能溢出

- Finding ID: `add80e55bad3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:202`
- Scanner: rule-based-scanner

```text
int n_addrs; /* len of addrs, may be 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:202 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:202 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 172. 整数运算可能溢出

- Finding ID: `7e727ef8ac24`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:214`
- Scanner: rule-based-scanner

```text
unsigned int flags;   /* RG_x flags */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:214 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:214 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 173. 整数运算可能溢出

- Finding ID: `d9362014d25b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:220`
- Scanner: rule-based-scanner

```text
unsigned int iflags;                /* RL_ flags, see route_list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:220 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:220 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 174. 整数运算可能溢出

- Finding ID: `665e55437e23`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:222`
- Scanner: rule-based-scanner

```text
unsigned int spec_flags;            /* RTSA_ flags, route_special_addr */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:222 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:222 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 175. 整数运算可能溢出

- Finding ID: `e6a9ce19c26e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:228`
- Scanner: rule-based-scanner

```text
unsigned int flags;                 /* RG_x flags, see route_option_list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:228 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:228 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 176. 整数运算可能溢出

- Finding ID: `d6919b038af3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:369`
- Scanner: rule-based-scanner

```text
const int addrlen = sizeof(in_addr_t) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:369 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/route.h:369 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 177. 整数运算可能溢出

- Finding ID: `1ac31509bbca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/run_command.c:40`
- Scanner: rule-based-scanner

```text
static int script_security_level = SSEC_BUILT_IN; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/run_command.c:40 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/run_command.c:40 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 178. 整数运算可能溢出

- Finding ID: `373d45b10959`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/schedule.h:47`
- Scanner: rule-based-scanner

```text
unsigned int pri;            /* random treap priority */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/schedule.h:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/schedule.h:47 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 179. 整数运算可能溢出

- Finding ID: `8f4829294c58`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/shaper.h:167`
- Scanner: rule-based-scanner

```text
const int new_bandwidth = orig_bandwidth + (orig_bandwidth * pct / 100);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/shaper.h:167 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/shaper.h:167 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 180. 整数运算可能溢出

- Finding ID: `ca93f27a0ff2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/sig.c:251`
- Scanner: rule-based-scanner

```text
static int signal_mode; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/sig.c:251 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/sig.c:251 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 181. 整数运算可能溢出

- Finding ID: `3060dc476914`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.c:493`
- Scanner: rule-based-scanner

```text
const int fail_wait_interval = 5; /* seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:493 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.c:493 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 182. 整数运算可能溢出

- Finding ID: `85ff5500e1b3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.c:1417`
- Scanner: rule-based-scanner

```text
int v6only = ipv6only ? 1 : 0;  /* setsockopt must have an "int" */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:1417 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.c:1417 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 183. 整数运算可能溢出

- Finding ID: `60a3fc6b7398`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.h:120`
- Scanner: rule-based-scanner

```text
int proto;                  /* Protocol (PROTO_x defined below) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.h:120 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.h:120 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 184. 整数运算可能溢出

- Finding ID: `210691b9c481`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.h:123`
- Scanner: rule-based-scanner

```text
int mtu_changed;            /* Set to true when mtu value is changed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.h:123 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.h:123 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 185. 整数运算可能溢出

- Finding ID: `f6cf41364998`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.h:202`
- Scanner: rule-based-scanner

```text
int mtu;                    /* OS discovered MTU, or 0 if unknown */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.h:202 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/socket.h:202 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 186. 整数运算可能溢出

- Finding ID: `bf1a046f1a2f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:70`
- Scanner: rule-based-scanner

```text
static int tls_handshake_success; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:70 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl.c:70 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 187. 整数运算可能溢出

- Finding ID: `3a686581624f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:71`
- Scanner: rule-based-scanner

```text
static int tls_handshake_error;   /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:71 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl.c:71 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 188. 整数运算可能溢出

- Finding ID: `a27df0eb6cd1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:72`
- Scanner: rule-based-scanner

```text
static int tls_packets_generated; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl.c:72 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 189. 整数运算可能溢出

- Finding ID: `f307a2da0fcb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:73`
- Scanner: rule-based-scanner

```text
static int tls_packets_sent;      /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:73 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl.c:73 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 190. 整数运算可能溢出

- Finding ID: `69b1db4070b2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:2310`
- Scanner: rule-based-scanner

```text
unsigned int len = (size * 2) + 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:2310 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl.c:2310 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 191. 整数运算可能溢出

- Finding ID: `60043719c138`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:2778`
- Scanner: rule-based-scanner

```text
int maxlen = max_pkt_len * rel_avail;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:2778 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl.c:2778 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 192. 整数运算可能溢出

- Finding ID: `f4ac07bf502d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:221`
- Scanner: rule-based-scanner

```text
int initial_opcode;         /* our initial P_ opcode */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:221 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_common.h:221 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 193. 整数运算可能溢出

- Finding ID: `d40ce3e3b4b2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:484`
- Scanner: rule-based-scanner

```text
int initial_opcode;         /* our initial P_ opcode */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:484 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_common.h:484 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 194. 整数运算可能溢出

- Finding ID: `2dc3faa6bafd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:494`
- Scanner: rule-based-scanner

```text
int limit_next;             /* used for traffic shaping on the control channel */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:494 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_common.h:494 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 195. 整数运算可能溢出

- Finding ID: `863b5f62d52b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:615`
- Scanner: rule-based-scanner

```text
int n_hard_errors; /* errors due to TLS negotiation failure */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:615 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_common.h:615 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 196. 整数运算可能溢出

- Finding ID: `0e9a40e2be09`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:616`
- Scanner: rule-based-scanner

```text
int n_soft_errors; /* errors due to unrecognized or failed-to-authenticate incoming packets */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:616 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_common.h:616 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 197. 整数运算可能溢出

- Finding ID: `912630e0b12b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_openssl.c:81`
- Scanner: rule-based-scanner

```text
int mydata_index; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.c:81 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_openssl.c:81 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 198. 整数运算可能溢出

- Finding ID: `7fc6258f85f9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_openssl.c:1751`
- Scanner: rule-based-scanner

```text
static const int biofp_reopen_interval = 600;  /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.c:1751 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_openssl.c:1751 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 199. 整数运算可能溢出

- Finding ID: `1f99f7992852`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_openssl.h:56`
- Scanner: rule-based-scanner

```text
extern int mydata_index; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.h:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_openssl.h:56 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 200. 整数运算可能溢出

- Finding ID: `a3736819f863`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_verify_mbedtls.c:208`
- Scanner: rule-based-scanner

```text
size_t len = cert->serial.len * 3 + 1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_verify_mbedtls.c:208 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/ssl_verify_mbedtls.c:208 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 201. 整数运算可能溢出

- Finding ID: `ac7494a75e37`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.c:5882`
- Scanner: rule-based-scanner

```text
const int size = len * sizeof(uint32_t);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.c:5882 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.c:5882 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 202. 整数运算可能溢出

- Finding ID: `b8cef5f290c6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:103`
- Scanner: rule-based-scanner

```text
int netbios_node_type;   /* NBT 1,2,4,8 (46) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.h:103 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 203. 整数运算可能溢出

- Finding ID: `44bd989e9dbc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:162`
- Scanner: rule-based-scanner

```text
int dummy; /* not used */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:162 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.h:162 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 204. 整数运算可能溢出

- Finding ID: `dd455bd337e5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:175`
- Scanner: rule-based-scanner

```text
int type; /* DEV_TYPE_x as defined in proto.h */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:175 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.h:175 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 205. 整数运算可能溢出

- Finding ID: `97ae8e1635ca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:178`
- Scanner: rule-based-scanner

```text
int topology; /* one of the TOP_x values */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:178 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.h:178 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 206. 整数运算可能溢出

- Finding ID: `42bce1d59f60`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:222`
- Scanner: rule-based-scanner

```text
int fd; /* file descriptor for TUN/TAP dev */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:222 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/tun.h:222 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 207. 整数运算可能溢出

- Finding ID: `694334a7f57a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/win32.c:64`
- Scanner: rule-based-scanner

```text
static int tap_metric_v4 = -1; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/win32.c:64 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 208. 整数运算可能溢出

- Finding ID: `dadb8c4f10e0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/win32.c:65`
- Scanner: rule-based-scanner

```text
static int tap_metric_v6 = -1; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/win32.c:65 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 209. 整数运算可能溢出

- Finding ID: `25d79d63aff3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/xkey_common.h:170`
- Scanner: rule-based-scanner

```text
int emLen = (modBits - 1 + 7)/8; /* ceil((modBits - 1)/8) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/xkey_common.h:170 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/xkey_common.h:170 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 210. 整数运算可能溢出

- Finding ID: `85050ad6ca29`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/xkey_helper.c:74`
- Scanner: rule-based-scanner

```text
unsigned int len = (unsigned int) *buflen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/xkey_helper.c:74 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpn/xkey_helper.c:74 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 211. 整数运算可能溢出

- Finding ID: `e2cf44e67b79`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/msica_arg.c:59`
- Scanner: rule-based-scanner

```text
size_t argument_size = (_tcslen(argument) + 1) * sizeof(TCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/msica_arg.c:59 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnmsica/msica_arg.c:59 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 212. 整数运算可能溢出

- Finding ID: `b689e550e47f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/msica_arg.c:80`
- Scanner: rule-based-scanner

```text
size_t argument_size = (_tcslen(argument) + 1) * sizeof(TCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/msica_arg.c:80 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnmsica/msica_arg.c:80 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 213. 整数运算可能溢出

- Finding ID: `5cb1fcd6d01d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/msica_arg.c:97`
- Scanner: rule-based-scanner

```text
size_t size = 2 /*x + zero-terminator*/;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/msica_arg.c:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnmsica/msica_arg.c:97 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 214. 整数运算可能溢出

- Finding ID: `a7d1438bc89e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/openvpnmsica.c:1008`
- Scanner: rule-based-scanner

```text
for (int i = 1 /*CommandLineToArgvW injects msiexec.exe as szArg[0]*/; i < nArgs; ++i)
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/openvpnmsica.c:1008 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnmsica/openvpnmsica.c:1008 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 215. 整数运算可能溢出

- Finding ID: `5a8dd8f616d6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1041`
- Scanner: rule-based-scanner

```text
int timeout = 30000; /* in msec */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1041 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnserv/interactive.c:1041 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 216. 整数运算可能溢出

- Finding ID: `23c1c07d4de8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1100`
- Scanner: rule-based-scanner

```text
int timeout = 30000; /* in msec */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1100 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnserv/interactive.c:1100 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 217. 整数运算可能溢出

- Finding ID: `51b0747ae9d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1159`
- Scanner: rule-based-scanner

```text
int timeout = 10000; /* in msec */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1159 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnserv/interactive.c:1159 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 218. 整数运算可能溢出

- Finding ID: `e000b31c0481`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1174`
- Scanner: rule-based-scanner

```text
size_t ncmdline = wcslen(fmt) + 20 + wcslen(action) /* max 20 for ifindex */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1174 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnserv/interactive.c:1174 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 219. 整数运算可能溢出

- Finding ID: `576592316bfe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/validate.c:264`
- Scanner: rule-based-scanner

```text
int nloop = 0; /* a counter used to not get stuck in the do .. while() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/validate.c:264 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/openvpnserv/validate.c:264 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 220. 整数运算可能溢出

- Finding ID: `e340075604c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/plugins/auth-pam/auth-pam.c:429`
- Scanner: rule-based-scanner

```text
const int base = base_parms + i * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/auth-pam.c:429 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/plugins/auth-pam/auth-pam.c:429 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argv(argv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 221. 整数运算可能溢出

- Finding ID: `b3342fd5d64a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/plugins/auth-pam/utils.c:52`
- Scanner: rule-based-scanner

```text
size_t templen = tosearchlen * replacewithlen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/utils.c:52 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/plugins/auth-pam/utils.c:52 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 222. 整数运算可能溢出

- Finding ID: `1e22c422fae4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tapctl/error.c:26`
- Scanner: rule-based-scanner

```text
unsigned int x_debug_level; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tapctl/error.c:26 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tapctl/error.c:26 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 223. 整数运算可能溢出

- Finding ID: `8abbc0efa84e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tapctl/tap.c:1310`
- Scanner: rule-based-scanner

```text
size_t hwid_size = (_tcszlen(szzDeviceHardwareIDs) + 1) * sizeof(TCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tapctl/tap.c:1310 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tapctl/tap.c:1310 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 224. 整数运算可能溢出

- Finding ID: `9e81e65c2895`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tapctl/tap.c:1311`
- Scanner: rule-based-scanner

```text
size_t name_size = (_tcslen(szName) + 1) * sizeof(TCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tapctl/tap.c:1311 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | src/tapctl/tap.c:1311 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：read(read)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
