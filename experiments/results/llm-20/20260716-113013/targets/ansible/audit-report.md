# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\ansible-devel`
- Source files: 1741
- Languages: C#(13), Go(1), Python(1503), Shell(224)
- Frameworks: None detected
- Dependency files: pyproject.toml, requirements.txt, test/integration/targets/ansible-test-integration-constraints/ansible_collections/ns/col/tests/integration/requirements.txt, test/integration/targets/ansible-test-units-constraints/ansible_collections/ns/col/tests/unit/requirements.txt, test/integration/targets/collections_runtime_pythonpath/ansible-collection-python-dist-boo/pyproject.toml, test/units/requirements.txt
- Entry points: 77
- Symbols indexed: 500
- Data-flow facts: 1500

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 148
- Critical / High: 80
- Priority triage: 14
- Verified / Confirmed: 0
- Rejected: 3
- Filtering statistics: `{"raw": 237, "after_filter": 181, "after_dedup": 148, "security": 148, "quality": 0, "priority": 14, "review": 74, "context": 60}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0445, "total_input_tokens": 17417, "total_output_tokens": 3777, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 2020, "output_tokens": 1325, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5705, "output_tokens": 1251, "cost_cny": 0.0082}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 9692, "output_tokens": 1201, "cost_cny": 0.0363}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 2020, "output_tokens": 1325, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5705, "output_tokens": 1251, "cost_cny": 0.0082}, "deepseek:judge": {"calls": 3, "input_tokens": 9692, "output_tokens": 1201, "cost_cny": 0.0363}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | skipped | 未检索到该项目的审计历史记忆。 |
| recon-agent | repository_analysis | completed | 识别 1741 个源码文件、6 个依赖文件、77 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / unknown; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 148 个候选风险。 |
| multi-agent-llm-review-agent | top_n_llm_review | completed | Completed guaranteed LLM review for 3 of 3 selected findings. |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| evidence-planner | iterative_verification | completed | a274afcae23f: 1 轮迭代，覆盖率 0.67，裁决 Rejected。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| evidence-planner | iterative_verification | completed | 0fee91272144: 1 轮迭代，覆盖率 0.67，裁决 Rejected。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 67ca767f976a: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/local_sql_harness_with_docker_sandbox |
| evidence-planner | iterative_verification | completed | f6b4b28c68b7: 2 轮迭代，覆盖率 0.83，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | completed | target=controllable_source; cost=low; evidence_entries=19 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/local_command_construction_harness_with_docker_sandbox |
| evidence-planner | iterative_verification | completed | b73fe0ff2626: 3 轮迭代，覆盖率 0.83，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/local_command_construction_harness_with_docker_sandbox |
| evidence-planner | iterative_verification | completed | 2dab812ef68f: 2 轮迭代，覆盖率 0.83，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/local_command_construction_harness_with_docker_sandbox |
| evidence-planner | iterative_verification | completed | 08f9c1b0fd22: 2 轮迭代，覆盖率 0.83，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | completed | target=controllable_source; cost=low; evidence_entries=34 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 6058b7d31468: 3 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8977e6c1497e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4d059967704c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b65979cd4c69 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0742469f5a22 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6bf0e3e15b9c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c074ccedc3c1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，895affec761c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dd9fdbb4f91d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a51de611633a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，837a16a77430 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9955b34d9372 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d87a1f2bd10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ffec313c660c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e864cf3c7372 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c1cbb0e17b8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c69237cd09c7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dad63cec7cbc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d86bc8506802 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8fcbfccc36b4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4542d3326229 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，51e8d8cb3fc0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2385560bd8b2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，62c74995e70d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，62938641e935 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97ff8ca698b0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cc719aa6f0d4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，51d862ce4935 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，63a778384623 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4d056dddcc56 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，24b875252898 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e8699bb536a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，18da169ad9b4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，02bfa4ab5be9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c8e615cedae8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，84d8301a8767 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e8d95b8eb861 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，77d03d9907f1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b6bc94c776ad 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2102ea9abc0e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1bf315e210f7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af7ef4a7191d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，02616cdbc01e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d3e00362f0a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f836c12e1209 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2aff09f0ce95 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，903d97be8d6e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，20b8b564c17f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，954000059cc9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff9b4e5230b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，95e5b06fbc55 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e04f3dfeca0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3cb81a511628 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，53392af4e31f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e563f017e96d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a588b9b01e5d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e47472395e66 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，559580e33d50 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e9041732cc2f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e3a5d83bbb72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e6e71f376749 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a28b82219f59 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，255807afe67e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3bd045cd4c87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5c99099095da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e73f1c6af9d3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cbbfdeb36615 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a7ef83bd181b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3aa0bd20a9ea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f9a913231aeb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1b285d522b5c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3fdc7875e2b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e9aad4261d3b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，74100f1dbb87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8067c73edcf2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1b4f757669e9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8dc045d2ff7e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1d70e4dc7d85 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ee7e23bc7520 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0bee0cef5a70 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c68f1160dd2a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d68cfc5be549 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e1a04c98767 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a633c74e803e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dc07998a693e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9fac27280d6a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9d136612904a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2088daf99121 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ad962a2e8229 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，db5dfd3783f7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9a53b901a72c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，27c9d0df584d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0718230c59ad 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ab063b21e7d7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e560fa9477bd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3b5510a8645c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1a08ef591f3c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f1c66dfc611b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2747785e718a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a550ec06d8ed 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，820412db1fa5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1b8dd85d72b8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，487e1d52f34a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9707911a8f72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9eb4980c8e2a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a6e7a6d8e24f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a3660d58e57c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb98e826abea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，167fcade6a66 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aab412471b42 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e1ada785685 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ddcef306aec8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，30f12b098bdb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2749814e2256 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，75f5a733eff6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ac9db7a986fd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3cd822bb85c9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e15bac6bd9fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8393e2de412a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0bc5609be9b3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b38510b05b21 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7a55f1d2b0e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c4c6f34ff40d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8c5180ff50dd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，24f291dd6dad 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e2ba97f1e514 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，74ee96d8382a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a73734fc035 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e651daa68cf2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a4b625ac9c7a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c532828bb2e9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，10a44362c7c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，357fe9c13158 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3440de12bc3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97d6d02ce5a3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，901ac8cab9d0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d8df2e482d33 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3227de0a558c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，09a5e69121ad 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，633ca783da30 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b55899b489ae 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 148
- Reviewed findings: 4
- Validation artifacts: 6
- Evidence graphs: 148
- Evidence ledger entries: 430

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 179 | 9.47s | Rule scanner completed with 179 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\ansible\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 54 | 56.21s | Semgrep completed with 54 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\ansible\tool-execution\semgrep-execution.json |
| gitleaks | completed | 4 | 1.85s | Gitleaks completed with 4 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\ansible\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Insecure Deserialization | `lib/ansible/cli/scripts/ansible_connection_cli_stub.py` | 254 | 不安全反序列化可能触发代码执行 | Rejected | 0.50 |
| Critical | priority | Insecure Deserialization | `lib/ansible/cli/scripts/ansible_connection_cli_stub.py` | 255 | 不安全反序列化可能触发代码执行 | Rejected | 0.50 |
| Critical | priority | Insecure Deserialization | `lib/ansible/module_utils/service.py` | 257 | 不安全反序列化可能触发代码执行 | Rejected | 0.33 |
| High | priority | SQL Injection | `hacking/report.py` | 210 | SQL 查询疑似通过字符串拼接构造 | Needs Review | 0.83 |
| High | priority | Command Injection | `hacking/test-module.py` | 233 | 使用了 shell=True 的子进程调用 | Needs Review | 0.83 |
| High | priority | Command Injection | `hacking/test-module.py` | 262 | Python 命令执行参数可能可控 | Needs Review | 0.83 |
| High | priority | Command Injection | `hacking/test-module.py` | 264 | shell=True 的子进程调用可能使用 f-string 拼接命令 | Needs Review | 0.83 |
| High | priority | Command Injection | `lib/ansible/cli/__init__.py` | 524 | 使用了 shell=True 的子进程调用 | Needs Review | 0.67 |
| High | priority | Command Injection | `lib/ansible/plugins/lookup/lines.py` | 56 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | priority | Command Injection | `lib/ansible/plugins/lookup/pipe.py` | 68 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | priority | Unsafe Evaluation | `lib/ansible/plugins/strategy/__init__.py` | 1202 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | priority | Unsafe Evaluation | `lib/ansible/plugins/strategy/__init__.py` | 1225 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | priority | Unsafe Evaluation | `lib/ansible/utils/collection_loader/_collection_finder.py` | 583 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | priority | Unsafe Evaluation | `lib/ansible/utils/collection_loader/_collection_finder.py` | 614 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | review | Weak Cryptography | `lib/ansible/cli/scripts/ansible_connection_cli_stub.py` | 47 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/module_utils/connection.py` | 63 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/plugins/connection/ssh.py` | 605 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/plugins/inventory/__init__.py` | 314 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/plugins/inventory/__init__.py` | 318 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/plugins/lookup/password.py` | 271 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/vars/manager.py` | 85 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | review | Weak Cryptography | `lib/ansible/vars/manager.py` | 128 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| High | review | Command Injection | `hacking/azp/incidental.py` | 312 | Python 命令执行参数可能可控 | Needs Verification | 0.33 |
| High | review | SQL Injection | `hacking/create_deprecation_bug_reports.py` | 129 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `hacking/create_deprecation_bug_reports.py` | 163 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `hacking/create_deprecation_bug_reports.py` | 164 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `hacking/report.py` | 200 | Avoiding SQL string concatenation: untrusted input concatenated with raw SQL query can result in SQL Injection. In order to execute raw query safely, prepared statement should be used. SQLAlchemy provides TextualSQL to easily used prepared statement with named parameters. For complex SQL composition, use SQL Expression Language or Schema Definition Language. In most cases, SQLAlchemy ORM will be a better option. | Needs Review | 0.67 |
| High | review | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `hacking/report.py` | 201 | Avoiding SQL string concatenation: untrusted input concatenated with raw SQL query can result in SQL Injection. In order to execute raw query safely, prepared statement should be used. SQLAlchemy provides TextualSQL to easily used prepared statement with named parameters. For complex SQL composition, use SQL Expression Language or Schema Definition Language. In most cases, SQLAlchemy ORM will be a better option. | Needs Review | 0.67 |
| High | review | Command Injection | `hacking/test-module.py` | 182 | Python 命令执行参数可能可控 | Needs Review | 0.67 |
| High | review | Command Injection | `hacking/test-module.py` | 227 | Python 命令执行参数可能可控 | Needs Review | 0.67 |
| High | review | Command Injection | `hacking/update-sanity-requirements.py` | 50 | Python 命令执行参数可能可控 | Needs Verification | 0.33 |
| High | review | Command Injection | `hacking/update-sanity-requirements.py` | 55 | Python 命令执行参数可能可控 | Needs Review | 0.67 |
| High | review | Command Injection | `hacking/update-sanity-requirements.py` | 56 | Python 命令执行参数可能可控 | Needs Review | 0.67 |
| High | review | Command Injection | `hacking/update-sanity-requirements.py` | 63 | Python 命令执行参数可能可控 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/cli/__init__.py` | 511 | shell=True 的子进程调用可能使用 f-string 拼接命令 | Needs Verification | 0.33 |
| High | review | compatibility | `lib/ansible/compat/importlib_resources.py` | 19 | Found 'importlib.resources', which is a module only available on Python 3.7+. This does not work in lower versions, and therefore is not backwards compatible. Use importlib_resources instead for older Python versions. | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/executor/powershell/module_manifest.py` | 79 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/executor/powershell/module_manifest.py` | 162 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | SQL Injection | `lib/ansible/galaxy/collection/gpg.py` | 41 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | compatibility | `lib/ansible/galaxy/collection/gpg.py` | 73 | the `encoding` argument to Popen is only available on Python 3.6+ | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/basic.py` | 1945 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/common/respawn.py` | 62 | Python 命令执行参数可能可控 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/aix.py` | 168 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 59 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 64 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 67 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 70 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 74 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 76 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 79 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 85 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 94 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 97 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 99 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 101 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 111 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 124 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 129 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 134 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 152 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/hardware/hpux.py` | 154 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/system/distribution.py` | 594 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/module_utils/facts/system/service_mgr.py` | 90 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `lib/ansible/module_utils/six/__init__.py` | 746 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/cron.py` | 273 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/cron.py` | 324 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Secret Exposure | `lib/ansible/modules/expect.py` | 97 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Command Injection | `lib/ansible/modules/hostname.py` | 419 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/package_facts.py` | 429 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/rpm_key.py` | 212 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 152 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 166 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 169 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 179 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 198 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 199 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 261 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 289 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/modules/service_facts.py` | 300 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | SQL Injection | `lib/ansible/plugins/loader.py` | 1328 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `lib/ansible/plugins/loader.py` | 1329 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | Command Injection | `lib/ansible/plugins/lookup/pipe.py` | 22 | 使用了 shell=True 的子进程调用 | Needs Verification | 0.33 |
| High | review | SQL Injection | `lib/ansible/plugins/strategy/__init__.py` | 1237 | execute() 调用使用了字符串拼接的 SQL | Needs Verification | 0.33 |
| High | review | SQL Injection | `packaging/release.py` | 444 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `packaging/release.py` | 612 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `packaging/release.py` | 616 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `packaging/release.py` | 889 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| High | review | SQL Injection | `packaging/release.py` | 1454 | SQL 查询通过 f-string 插值构造 | Needs Verification | 0.33 |
| Medium | context | CWE-939: Improper Authorization in Handler for Custom URL Scheme | `.azure-pipelines/scripts/publish-codecov.py` | 81 | Detected a dynamic value being used with urllib. urllib supports 'file://' schemes, so a dynamic value controlled by a malicious actor may allow them to read arbitrary files. Audit uses of urllib calls to ensure user data cannot control the URLs, or consider using the 'requests' library instead. | Needs Review | 0.50 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/cli/doc.py` | 635 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Needs Review | 0.50 |
| Medium | context | Insecure Random | `lib/ansible/cli/pull.py` | 144 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/executor/powershell/module_manifest.py` | 322 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/module_utils/api.py` | 135 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `lib/ansible/module_utils/connection.py` | 58 | Avoid using `cPickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format. | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `lib/ansible/module_utils/connection.py` | 180 | Avoid using `cPickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format. | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `lib/ansible/module_utils/service.py` | 229 | Avoid using `pickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format. | Candidate | 0.33 |
| Medium | context | CWE-326: Inadequate Encryption Strength | `lib/ansible/module_utils/urls.py` | 150 | An insecure SSL version was detected. TLS versions 1.0, 1.1, and all SSL versions are considered weak encryption and are deprecated. Use 'ssl.PROTOCOL_TLSv1_2' or higher. | Candidate | 0.33 |
| Medium | context | CWE-326: Inadequate Encryption Strength | `lib/ansible/module_utils/urls.py` | 573 | 'ssl.wrap_socket()' is deprecated. This function creates an insecure socket without server name indication or hostname matching. Instead, create an SSL context using 'ssl.SSLContext()' and use that to wrap a socket. | Candidate | 0.33 |
| Medium | context | CWE-295: Improper Certificate Validation | `lib/ansible/module_utils/urls.py` | 616 | The HTTPSConnection API has changed frequently with minor releases of Python. Ensure you are using the API for your version of Python securely. For example, Python 3 versions prior to 3.4.3 will not verify SSL certificates by default. See https://docs.python.org/3/library/http.client.html#http.client.HTTPSConnection for more information. | Candidate | 0.33 |
| Medium | context | CWE-326: Inadequate Encryption Strength | `lib/ansible/module_utils/urls.py` | 1023 | The 'ssl' module disables insecure cipher suites by default. Therefore, use of 'set_ciphers()' should only be used when you have very specialized requirements. Otherwise, you risk lowering the security of the SSL channel. | Candidate | 0.33 |
| Medium | context | CWE-326: Inadequate Encryption Strength | `lib/ansible/module_utils/urls.py` | 1234 | 'ssl.wrap_socket()' is deprecated. This function creates an insecure socket without server name indication or hostname matching. Instead, create an SSL context using 'ssl.SSLContext()' and use that to wrap a socket. | Candidate | 0.33 |
| Medium | context | CWE-326: Inadequate Encryption Strength | `lib/ansible/module_utils/urls.py` | 1245 | 'ssl.wrap_socket()' is deprecated. This function creates an insecure socket without server name indication or hostname matching. Instead, create an SSL context using 'ssl.SSLContext()' and use that to wrap a socket. | Candidate | 0.33 |
| Medium | context | CWE-276: Incorrect Default Permissions | `lib/ansible/modules/apt.py` | 442 | These permissions `0o0755` are widely permissive and grant access to more people than may be necessary. A good default is `0o644` which gives read and write access to yourself and read access to everyone else. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/ansible/modules/apt.py` | 1356 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/modules/apt_repository.py` | 738 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-96: Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection') | `lib/ansible/modules/hostname.py` | 626 | Found non static data as an index to 'globals()'. This is extremely dangerous because it allows an attacker to execute arbitrary code on the system. Refactor your code not to use 'globals()'. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/ansible/parsing/vault/__init__.py` | 793 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/plugins/action/__init__.py` | 1140 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/plugins/action/reboot.py` | 303 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/plugins/filter/core.py` | 232 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | Insecure Random | `lib/ansible/plugins/shell/__init__.py` | 86 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 851 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 909 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 924 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 1120 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 1133 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 1183 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 1225 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `lib/ansible/utils/collection_loader/_collection_finder.py` | 1304 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `lib/ansible/utils/jsonrpc.py` | 87 | Avoid using `pickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/ansible/utils/vars.py` | 42 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-96: Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection') | `lib/ansible/vars/manager.py` | 298 | Found non static data as an index to 'globals()'. This is extremely dangerous because it allows an attacker to execute arbitrary code on the system. Refactor your code not to use 'globals()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `packaging/cli-doc/build.py` | 106 | Detected direct use of jinja2. If not done properly, this may bypass HTML escaping which opens up the application to cross-site scripting (XSS) vulnerabilities. Prefer using the Flask method 'render_template()' and templates with a '.html' extension in order to prevent XSS. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `packaging/cli-doc/build.py` | 108 | Detected direct use of jinja2. If not done properly, this may bypass HTML escaping which opens up the application to cross-site scripting (XSS) vulnerabilities. Prefer using the Flask method 'render_template()' and templates with a '.html' extension in order to prevent XSS. | Candidate | 0.33 |
| Medium | context | CWE-706: Use of Incorrectly-Resolved Name or Reference | `packaging/cli-doc/build.py` | 141 | Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `lib/ansible/module_utils/basic.py` | 1580 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/module_utils/basic.py` | 1595 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/assemble.py` | 242 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/assemble.py` | 247 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/assemble.py` | 253 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/copy.py` | 587 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/copy.py` | 592 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/copy.py` | 645 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/find.py` | 493 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/find.py` | 514 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/get_url.py` | 638 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/get_url.py` | 649 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/get_url.py` | 696 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/stat.py` | 524 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/uri.py` | 493 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/modules/uri.py` | 494 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Path Traversal | `lib/ansible/modules/yum_repository.py` | 558 | 文件路径可能由外部输入控制 | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `lib/ansible/plugins/action/fetch.py` | 184 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/plugins/action/fetch.py` | 199 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/plugins/connection/psrp.py` | 572 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/plugins/shell/sh.py` | 73 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `lib/ansible/utils/hashing.py` | 86 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Sensitive Data Exposure | `hacking/backport/backport_of_line_adder.py` | 237 | 敏感数据可能写入日志或错误响应 | Needs Review | 0.50 |

## Finding Details

### 1. 不安全反序列化可能触发代码执行

- Finding ID: `a274afcae23f`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `lib/ansible/cli/scripts/ansible_connection_cli_stub.py:254`
- Scanner: multi-scanner

```text
pc_data = pickle.loads(init_data, encoding='bytes')
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.50
- Missing evidence: 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/cli/scripts/ansible_connection_cli_stub.py:254 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| 反序列化数据来源可被外部控制 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：lock_path(function_parameter)。 |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 该脚本是Ansible连接插件的CLI存根，其stdin输入仅由受控的Ansible父进程（如ansible-playbook）通过内部管道提供，外部攻击者无法直接注入数据。此外，pickle.loads调用位于try-except块内，即使payload异常也不会导致代码执行（仅捕获异常并记录）。因此，该路径不可达且已有防护，属于误报。 |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/cli/scripts/ansible_connection_cli_stub.py:254 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：byte_stream(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：byte_stream(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：lock_path(function_parameter)。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 该脚本是Ansible连接插件的CLI存根，其stdin输入仅由受控的Ansible父进程（如ansible-playbook）通过内部管道提供，外部攻击者无法直接注入数据。此外，pickle.loads调用位于try-except块内，即使payload异常也不会导致代码执行（仅捕获异常并记录）。因此，该路径不可达且已有防护，属于误报。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.50 → 0.67 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Rejected
- Best reward: -7.2000
- Best coverage: 0.50
- Best path: safe_validation(verification, low)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: 该脚本是Ansible连接插件的CLI存根，其stdin输入仅由受控的Ansible父进程（如ansible-playbook）通过内部管道提供，外部攻击者无法直接注入数据。此外，pickle.loads调用位于try-except块内，即使payload异常也不会导致代码执行（仅捕获异常并记录）。因此，该路径不可达且已有防护，属于误报。
- Risk adjustment: 该漏洞不可利用，风险等级应为None。

Review evidence chain:

- 第一轮判断: 代码确实使用了pickle.loads进行反序列化，且数据来源于stdin，符合不安全反序列化的特征。然而，作为Ansible连接插件的CLI存根，其stdin输入通常由受控的父进程（如ansible-playbook）提供，而非直接暴露给不可信的外部用户，因此需要人工确认该进程的调用链和stdin来源是否严格受信。
- 第二轮质疑: 第一轮结论高估了风险。该脚本是Ansible连接插件的CLI存根，其stdin输入仅由受控的Ansible父进程（如ansible-playbook）通过内部管道提供，外部攻击者无法直接注入数据。此外，pickle.loads调用位于异常处理块内，即使payload异常也不会导致代码执行（仅捕获异常并记录）。因此，该路径不可达且已有防护，属于误报。
- 扫描器规则 `python.lang.security.deserialization.pickle.avoid-pickle` 命中了第254行的 `pickle.loads` 调用
- 反序列化的数据源 `init_data` 和 `opts_data` 来源于 `read_stream(stdin)`，即标准输入
- 代码上下文注释表明这是处理 play context data，属于内部进程间通信机制
- 该脚本仅由Ansible主进程通过子进程管道调用，stdin不受外部攻击者控制
- pickle.loads调用位于try-except块内，异常被捕获并记录，不会导致任意代码执行

Validation plan:

- 确认项目中调用该脚本的位置（如通过subprocess.Popen），验证stdin是否仅由受信父进程写入
- 在测试环境中，尝试通过管道向该脚本发送恶意pickle payload，观察是否触发代码执行（预期：异常被捕获，无代码执行）
- 检查Ansible配置中是否存在限制不可信用户调用该脚本的机制

Possible false-positive conditions:

- 该CLI脚本仅由受信任的本地Ansible主进程通过子进程管道调用，外部攻击者无法控制标准输入
- 进程间通信使用了内部管道，且输入数据在发送端已经过严格校验
- pickle.loads调用位于异常处理块内，即使payload异常也不会导致代码执行
- 该CLI脚本仅由受信任的本地Ansible主进程通过子进程管道调用，外部攻击者无法控制标准输入
- 进程间通信使用了内部管道，且输入数据在发送端已经过严格校验
- pickle.loads调用位于异常处理块内，即使payload异常也不会导致代码执行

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

- 候选风险位于 `lib/ansible/cli/scripts/ansible_connection_cli_stub.py:254`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/a274afcae23f_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 2. 不安全反序列化可能触发代码执行

- Finding ID: `0fee91272144`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `lib/ansible/cli/scripts/ansible_connection_cli_stub.py:255`
- Scanner: multi-scanner

```text
options = pickle.loads(opts_data, encoding='bytes')
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.50
- Missing evidence: 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/cli/scripts/ansible_connection_cli_stub.py:255 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| 反序列化数据来源可被外部控制 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：lock_path(function_parameter)。 |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 该脚本的stdin由Ansible父进程通过内部管道写入，外部攻击者无法直接注入恶意pickle数据。代码注释明确说明stdin用于内部数据交换，且调用上下文受控，不存在外部可控的输入源。因此，pickle反序列化不构成可利用的安全漏洞。 |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/cli/scripts/ansible_connection_cli_stub.py:255 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：byte_stream(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：byte_stream(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：lock_path(function_parameter)。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 该脚本的stdin由Ansible父进程通过内部管道写入，外部攻击者无法直接注入恶意pickle数据。代码注释明确说明stdin用于内部数据交换，且调用上下文受控，不存在外部可控的输入源。因此，pickle反序列化不构成可利用的安全漏洞。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.50 → 0.67 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Rejected
- Best reward: -7.2000
- Best coverage: 0.50
- Best path: safe_validation(verification, low)

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: false_positive
- Confidence: High
- Rationale: 该脚本的stdin由Ansible父进程通过内部管道写入，外部攻击者无法直接注入恶意pickle数据。代码注释明确说明stdin用于内部数据交换，且调用上下文受控，不存在外部可控的输入源。因此，pickle反序列化不构成可利用的安全漏洞。
- Risk adjustment: 建议关闭此发现，或降级为Info级别作为代码质量提示。

Review evidence chain:

- 第一轮判断: 代码确实使用了pickle.loads反序列化来自stdin的数据，存在潜在的不安全反序列化风险。然而，该脚本作为Ansible连接插件的CLI存根，其stdin输入通常由父进程（如ansible-playbook）通过受控的内部管道写入，而非直接暴露给不可信的外部用户。是否构成真实漏洞取决于该进程的stdin是否可被外部攻击者劫持或控制，需要人工确认其调用上下文与部署环境。
- 第二轮质疑: 第一轮结论高估了风险。该脚本的stdin由Ansible父进程通过内部管道写入，外部攻击者无法直接注入恶意pickle数据。此外，代码中使用了pickle.loads，但输入源完全受控，且存在异常处理，实际利用路径不可达。
- 扫描器规则命中pickle.loads，但数据源为stdin，而stdin由可信父进程控制
- 代码注释明确说明stdin用于内部数据交换，非外部输入
- 第二轮质疑确认stdin不可被外部劫持，且无证据表明存在外部可控路径

Validation plan:

- 确认该脚本的调用方式：通过ansible-connection命令启动，stdin来自父进程的管道
- 检查是否存在任何配置或机制允许外部用户直接向该脚本的stdin写入数据（如SSH ForceCommand）
- 在隔离环境中模拟正常调用，验证stdin内容是否完全由Ansible内部生成

Possible false-positive conditions:

- stdin由Ansible父进程控制，外部攻击者无法直接访问
- 该脚本仅在受控的Ansible执行环境中运行，不暴露给不可信用户
- 即使存在pickle反序列化，由于输入不可控，无法触发任意代码执行
- stdin由Ansible父进程控制，外部攻击者无法直接访问
- 该脚本仅在受控的Ansible执行环境中运行，不暴露给不可信用户
- 即使存在pickle反序列化，由于输入不可控，无法触发任意代码执行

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

- 候选风险位于 `lib/ansible/cli/scripts/ansible_connection_cli_stub.py:255`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/0fee91272144_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 3. 不安全反序列化可能触发代码执行

- Finding ID: `67ca767f976a`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `lib/ansible/module_utils/service.py:257`
- Scanner: multi-scanner

```text
return pickle.loads(to_bytes(return_data, errors=errors))
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/module_utils/service.py:257 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | The pickle.loads call deserializes data from an anonymous pipe created by os.pipe(), which is only accessible to the same process and its children. The comment explicitly states the pickle is sent to itself within the same Python interpreter, confirming the data source is internal and trusted. No external input can reach this sink. |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/module_utils/service.py:257 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | The pickle.loads call deserializes data from an anonymous pipe created by os.pipe(), which is only accessible to the same process and its children. The comment explicitly states the pickle is sent to itself within the same Python interpreter, confirming the data source is internal and trusted. No external input can reach this sink. |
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
- Rationale: The pickle.loads call deserializes data from an anonymous pipe created by os.pipe(), which is only accessible to the same process and its children. The comment explicitly states the pickle is sent to itself within the same Python interpreter, confirming the data source is internal and trusted. No external input can reach this sink.
- Risk adjustment: None; this finding is a false positive and should be closed.

Review evidence chain:

- 第一轮判断: 虽然代码确实使用了不安全的 pickle.loads 进行反序列化，但注释明确指出该模块是将 pickle 发送给自身（同一 Python 解释器进程间通信），数据源并非不可信的外部输入。然而，仍需确认该管道是否可能被同一系统上的其他进程写入或被外部参数劫持，以彻底排除风险。
- 第二轮质疑: 第一轮结论高估了风险。管道写入端完全由同一模块内部控制，且管道是匿名管道（通过os.pipe()创建），未暴露给文件系统或其他进程。代码注释明确说明pickle发送给自身，数据源为同一Python解释器内的IPC通信，不存在外部攻击面。因此，该发现为误报。
- Sink: pickle.loads at line 257
- Data source: return_data accumulated from os.read(pipe[0], chunk) at line 249
- pipe is created by os.pipe() (anonymous pipe, not exposed to filesystem)
- Comment at lines 254-256: 'this module sends the pickle to itself (thus same python interpreter)'
- No external parameters or user-controlled data influence the pipe content

Validation plan:

- Verify that pipe is created via os.pipe() and not a named pipe or inherited file descriptor.
- Confirm that the writing end of the pipe is within the same module and only writes data from internal, trusted sources (e.g., child process return values).
- Attempt to write to the pipe from an external process to confirm access is denied due to file descriptor isolation.

Possible false-positive conditions:

- 匿名管道仅对创建进程及其子进程可见，其他进程无法写入
- 写入端代码不接收外部输入，数据完全由模块内部生成
- 该模块仅在Ansible受控环境中使用，攻击者无法直接访问管道
- Anonymous pipes are only accessible to the creating process and its children; other processes cannot write to them.
- The writing code does not accept external input; data is generated internally.
- The module is used in a controlled Ansible environment where attackers cannot directly access the pipe.

### 4. SQL 查询疑似通过字符串拼接构造

- Finding ID: `f6b4b28c68b7`
- Category: SQL Injection
- Severity: High
- Confidence: High
- Location: `hacking/report.py:210`
- Scanner: multi-scanner

```text
cursor.execute('INSERT INTO %s VALUES (%s)' % (name, values), row)
```

Scanner evidence: rule-based-scanner: 规则 `python-sql-string-formatting` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location.

Recommendation: 使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.83
- Missing evidence: 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | hacking/report.py:210 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-sql-string-formatting` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/report.py:210 中 `populate_table` 将 name 传入 `cursor.execute`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2019-10098: MacCMS v10 allows SQL injection via the application/admin/controller route parameters, enabling unauthorized database access and data exfiltration. Fixed in: patched in later commit Affected: MacCMS v |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | hacking/report.py:210 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-sql-string-formatting` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/report.py:210 中 `populate_table` 将 name 传入 `cursor.execute`。 |
| safe-validation-generator | verification | Unknown | high | 已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2023-36884: SQL injection in SQL Server Reporting Services (SSRS) via crafted URL parameters allows remote code execution through SQL command injection. Fixed in: see Microsoft guidance Affected: Microsoft Office |
| knowledge-base-agent | missing_guard | Supported | low | CWE-172: The product does not properly encode or decode the data, resulting in unexpected values. Mitigations: While it is risky to use dynamically-generated query strings, code, or commands that mix control a |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2019-10098: MacCMS v10 allows SQL injection via the application/admin/controller route parameters, enabling unauthorized database access and data exfiltration. Fixed in: patched in later commit Affected: MacCMS v |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.67 → 0.83 | 0.1600 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 2 | safe_validation | verification | low | 0.83 → 0.83 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Automatic validation artifact:

- Status: prepared
- Type: local_sql_harness_with_docker_sandbox
- Safety level: local_in_memory_only
- Summary: 已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。

Validation steps:

- 阅读生成脚本，确认 payload 是无害演示数据。
- 可直接运行 Python 脚本，或使用同目录 Dockerfile 构建隔离运行环境。
- 比较 vulnerable row count 与 safe row count。
- 将目标代码改为参数化查询后重新扫描。

Validation evidence:

- 候选 SQL 构造点位于 `hacking/report.py:210`。
- 验证脚本只使用内存数据库和样例数据，不连接真实数据库。
- Docker 沙箱仅复制验证脚本并在无项目源码写入的容器中运行。

Safe payloads:

- `alice' OR '1'='1`

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/f6b4b28c68b7_sql_validation.py`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/f6b4b28c68b7.Dockerfile`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/f6b4b28c68b7_run_docker.ps1`

Limitations:

- 脚本证明的是风险机制，仍需追踪真实业务入口和参数来源。

### 5. 使用了 shell=True 的子进程调用

- Finding ID: `b73fe0ff2626`
- Category: Command Injection
- Severity: High
- Confidence: High
- Location: `hacking/test-module.py:233`
- Scanner: multi-scanner

```text
cmd = subprocess.Popen(invoke, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
```

Scanner evidence: rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location.

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.83
- Missing evidence: 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | hacking/test-module.py:233 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | ast-analysis-agent | hacking/test-module.py:264 calls subprocess.call with externally influenced data. |
| Source 到 Sink 的传播路径可解释 | Supported | ast-analysis-agent | hacking/test-module.py:227 中 `runtest` 将 modfile 传入 `os.system`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2024-3094: Malicious backdoor inserted into xz-utils 5.6.0 and 5.6.1 allows command injection via crafted SSH connections through the compromised liblzma library. Fixed in: 5.4.6 (revert), 5.6.2 (fixed) Affected |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | hacking/test-module.py:233 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| safe-validation-generator | verification | Unknown | high | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:96 calls parse_kv with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:98 calls argsfile.write with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:140 calls utils_vars.combine_vars with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:140 calls loader.load_from_file with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:144 calls utils_vars.combine_vars with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:144 calls loader.load with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:148 calls parse_kv with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:156 calls os.path.basename with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:158 calls module_common.modify_module with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:169 calls os.path.expanduser with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:182 calls os.system with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:188 calls command.extend with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:227 中 `runtest` 将 modfile 传入 `os.system`。 |
| ast-analysis-agent | propagation | Supported | low | hacking/test-module.py:227 中 `runtest` 将 modfile 传入 `os.system`。 |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:223 calls ansiballz_setup with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:227 calls os.system with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:259 calls ansiballz_setup with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:262 calls subprocess.call with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | hacking/test-module.py:264 calls subprocess.call with externally influenced data. |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2024-23897: Jenkins CLI command parser allows argument injection leading to arbitrary file read; combined with database access enables SQL injection via credential theft. Fixed in: 2.442, LTS 2.426.3 Affected: Je |
| knowledge-base-agent | missing_guard | Supported | low | CWE-88: be used to escape a single argument to system(), or exec() can be called with an array of arguments. In C, code can often be refactored from using system() - which accepts a single string - to using e |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2024-3094: Malicious backdoor inserted into xz-utils 5.6.0 and 5.6.1 allows command injection via crafted SSH connections through the compromised liblzma library. Fixed in: 5.4.6 (revert), 5.6.2 (fixed) Affected |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.67 | 0.3400 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.67 → 0.83 | 0.1600 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | safe_validation | verification | low | 0.83 → 0.83 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Automatic validation artifact:

- Status: prepared
- Type: local_command_construction_harness_with_docker_sandbox
- Safety level: dry_run_no_execution
- Summary: 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。

Validation steps:

- 阅读生成脚本，确认它不会执行 shell 命令。
- 运行脚本查看 unsafe command string 如何吸收 payload。
- 将目标代码改为参数数组调用，并避免 shell=True 或 shell 拼接。

Validation evidence:

- 候选命令执行点位于 `hacking/test-module.py:233`。
- 验证脚本使用 harmless payload，并明确不执行构造出的命令。
- Docker 沙箱默认不挂载目标仓库，降低验证误操作风险。

Safe payloads:

- `127.0.0.1 && echo audit_test`

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/b73fe0ff2626_command_validation.py`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/b73fe0ff2626.Dockerfile`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/b73fe0ff2626_run_docker.ps1`

Limitations:

- 脚本不执行目标项目代码，因此不能单独证明业务路径可达。

### 6. Python 命令执行参数可能可控

- Finding ID: `2dab812ef68f`
- Category: Command Injection
- Severity: High
- Confidence: High
- Location: `hacking/test-module.py:262`
- Scanner: multi-scanner

```text
subprocess.call("%s %s %s" % (debugger, modfile, argspath), shell=True)
```

Scanner evidence: rule-based-scanner: 规则 `python-command-injection` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location.

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.83
- Missing evidence: 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | hacking/test-module.py:262 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-command-injection` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：debugger(function_parameter), modfile(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/test-module.py:264 中 `rundebug` 将 debugger, modfile 传入 `subprocess.call`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-78: The product constructs all or part of an OS command using externally-influenced input from an upstream component, but it does not neutralize or incorrectly neutralizes special elements that could modi |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | hacking/test-module.py:262 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-command-injection` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argspath(function_parameter), debugger(function_parameter), modfile(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/test-module.py:262 中 `rundebug` 将 argspath, debugger, modfile 传入 `subprocess.call`。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：debugger(function_parameter), modfile(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/test-module.py:264 中 `rundebug` 将 debugger, modfile 传入 `subprocess.call`。 |
| safe-validation-generator | verification | Unknown | high | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2024-23897: Jenkins CLI command parser allows argument injection leading to arbitrary file read; combined with database access enables SQL injection via credential theft. Fixed in: 2.442, LTS 2.426.3 Affected: Je |
| knowledge-base-agent | missing_guard | Supported | low | CWE-88: be used to escape a single argument to system(), or exec() can be called with an array of arguments. In C, code can often be refactored from using system() - which accepts a single string - to using e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: The product constructs all or part of an OS command using externally-influenced input from an upstream component, but it does not neutralize or incorrectly neutralizes special elements that could modi |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.67 → 0.83 | 0.1600 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 2 | safe_validation | verification | low | 0.83 → 0.83 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Automatic validation artifact:

- Status: prepared
- Type: local_command_construction_harness_with_docker_sandbox
- Safety level: dry_run_no_execution
- Summary: 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。

Validation steps:

- 阅读生成脚本，确认它不会执行 shell 命令。
- 运行脚本查看 unsafe command string 如何吸收 payload。
- 将目标代码改为参数数组调用，并避免 shell=True 或 shell 拼接。

Validation evidence:

- 候选命令执行点位于 `hacking/test-module.py:262`。
- 验证脚本使用 harmless payload，并明确不执行构造出的命令。
- Docker 沙箱默认不挂载目标仓库，降低验证误操作风险。

Safe payloads:

- `127.0.0.1 && echo audit_test`

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/2dab812ef68f_command_validation.py`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/2dab812ef68f.Dockerfile`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/2dab812ef68f_run_docker.ps1`

Limitations:

- 脚本不执行目标项目代码，因此不能单独证明业务路径可达。

### 7. shell=True 的子进程调用可能使用 f-string 拼接命令

- Finding ID: `08f9c1b0fd22`
- Category: Command Injection
- Severity: High
- Confidence: High
- Location: `hacking/test-module.py:264`
- Scanner: multi-scanner

```text
subprocess.call("%s %s" % (debugger, modfile), shell=True)
```

Scanner evidence: rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-command-injection` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location.

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.83
- Missing evidence: 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | hacking/test-module.py:264 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-command-injection` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：debugger(function_parameter), modfile(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/test-module.py:264 中 `rundebug` 将 debugger, modfile 传入 `subprocess.call`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-553: A possible shell file exists in /cgi-bin/ or other accessible directories. This is extremely dangerous and can be used by an attacker to execute commands on the web server.  Mitigations: Remove any Sh |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | hacking/test-module.py:264 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-command-injection` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：argspath(function_parameter), debugger(function_parameter), modfile(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/test-module.py:262 中 `rundebug` 将 argspath, debugger, modfile 传入 `subprocess.call`。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：debugger(function_parameter), modfile(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/test-module.py:264 中 `rundebug` 将 debugger, modfile 传入 `subprocess.call`。 |
| safe-validation-generator | verification | Unknown | high | 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2024-23897: Jenkins CLI command parser allows argument injection leading to arbitrary file read; combined with database access enables SQL injection via credential theft. Fixed in: 2.442, LTS 2.426.3 Affected: Je |
| knowledge-base-agent | missing_guard | Supported | low | CWE-88: be used to escape a single argument to system(), or exec() can be called with an array of arguments. In C, code can often be refactored from using system() - which accepts a single string - to using e |
| knowledge-base-agent | missing_guard | Supported | low | CWE-553: A possible shell file exists in /cgi-bin/ or other accessible directories. This is extremely dangerous and can be used by an attacker to execute commands on the web server.  Mitigations: Remove any Sh |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | rag_lookup | missing_guard | low | 0.67 → 0.83 | 0.1600 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 2 | safe_validation | verification | low | 0.83 → 0.83 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Automatic validation artifact:

- Status: prepared
- Type: local_command_construction_harness_with_docker_sandbox
- Safety level: dry_run_no_execution
- Summary: 已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。

Validation steps:

- 阅读生成脚本，确认它不会执行 shell 命令。
- 运行脚本查看 unsafe command string 如何吸收 payload。
- 将目标代码改为参数数组调用，并避免 shell=True 或 shell 拼接。

Validation evidence:

- 候选命令执行点位于 `hacking/test-module.py:264`。
- 验证脚本使用 harmless payload，并明确不执行构造出的命令。
- Docker 沙箱默认不挂载目标仓库，降低验证误操作风险。

Safe payloads:

- `127.0.0.1 && echo audit_test`

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/08f9c1b0fd22_command_validation.py`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/08f9c1b0fd22.Dockerfile`
- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-113013/targets/ansible/validation/08f9c1b0fd22_run_docker.ps1`

Limitations:

- 脚本不执行目标项目代码，因此不能单独证明业务路径可达。

### 8. 使用了 shell=True 的子进程调用

- Finding ID: `6058b7d31468`
- Category: Command Injection
- Severity: High
- Confidence: High
- Location: `lib/ansible/cli/__init__.py:524`
- Scanner: multi-scanner

```text
cmd = subprocess.Popen(CLI.PAGER, shell=True, stdin=subprocess.PIPE, stdout=sys.stdout)
```

Scanner evidence: rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location.

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/cli/__init__.py:524 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | ast-analysis-agent | lib/ansible/cli/__init__.py:658 calls cls with externally influenced data. |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CVE-2024-3094: Malicious backdoor inserted into xz-utils 5.6.0 and 5.6.1 allows command injection via crafted SSH connections through the compromised liblzma library. Fixed in: 5.4.6 (revert), 5.6.2 (fixed) Affected |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/cli/__init__.py:524 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:165 calls display.vv with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:165 calls to_text with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:165 calls opt_help.version with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:254 calls CLI.build_vault_ids with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:296 calls get_file_vault_secret with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:330 calls getpass.getpass with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:390 calls opt_help.create_base_parser with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:412 calls hasattr with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:418 calls hasattr with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:426 calls hasattr with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:434 calls hasattr with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:439 calls isinstance with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:462 calls argcomplete.autocomplete with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:465 calls self.parser.parse_args with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:468 calls self.parser.exit with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:504 calls display.display with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:507 calls display.display with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:509 calls CLI.pager_pipe with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:514 calls CLI.pager_pipe with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:516 calls display.display with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:525 calls cmd.communicate with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:525 calls to_bytes with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:576 calls len with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:582 calls inventory.subset with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:584 calls inventory.list_hosts with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:593 calls to_bytes with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:600 calls AnsibleError with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:603 calls display.vvvv with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:603 calls to_text with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:609 calls AnsibleError with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:614 calls AnsibleError with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:623 calls AnsibleError with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:628 calls AnsibleError with externally influenced data. |
| ast-analysis-agent | controllable_source | Supported | low | lib/ansible/cli/__init__.py:658 calls cls with externally influenced data. |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2024-23897: Jenkins CLI command parser allows argument injection leading to arbitrary file read; combined with database access enables SQL injection via credential theft. Fixed in: 2.442, LTS 2.426.3 Affected: Je |
| knowledge-base-agent | missing_guard | Supported | low | CWE-553: A possible shell file exists in /cgi-bin/ or other accessible directories. This is extremely dangerous and can be used by an attacker to execute commands on the web server.  Mitigations: Remove any Sh |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2024-3094: Malicious backdoor inserted into xz-utils 5.6.0 and 5.6.1 allows command injection via crafted SSH connections through the compromised liblzma library. Fixed in: 5.4.6 (revert), 5.6.2 (fixed) Affected |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.50 | 0.1700 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 2 | rag_lookup | missing_guard | low | 0.50 → 0.67 | 0.1700 | RAG 检索 CWE 缓解模式和 OWASP 防护指南 |
| 3 | heuristic_review | propagation | low | 0.67 → 0.67 | 0.0000 | 启发式复核快速判断传播路径和防护缺失 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: heuristic-review-agent
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: 命令执行点包含动态参数构造，关键是确认参数是否可被攻击者控制。
- Risk adjustment: 外部可控且启用 shell 时保持 High；内部常量或白名单输入可降级。

Review evidence chain:

- 发现命令执行 API 调用 `lib/ansible/cli/__init__.py:524`。
- 命令字符串疑似包含动态拼接内容。
- 若动态内容来自外部输入，攻击者可能追加额外命令或改变参数语义。

Validation plan:

- 追踪命令参数来源，确认是否来自请求参数、表单、配置文件或 CLI。
- 在本地沙箱使用 harmless payload，例如追加 `echo audit_test`，验证是否会改变命令行为。
- 改用参数数组调用并关闭 shell 后，再确认 payload 不再改变命令行语义。

Possible false-positive conditions:

- 如果参数经过严格白名单校验，或命令 API 未启用 shell，风险可能降低。

### 9. 使用了 shell=True 的子进程调用

- Finding ID: `8977e6c1497e`
- Category: Command Injection
- Severity: High
- Confidence: High
- Location: `lib/ansible/plugins/lookup/lines.py:56`
- Scanner: multi-scanner

```text
p = subprocess.Popen(term, cwd=self._loader.get_basedir(), shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
```

Scanner evidence: rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location.

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/lookup/lines.py:56 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/lookup/lines.py:56 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. 使用了 shell=True 的子进程调用

- Finding ID: `4d059967704c`
- Category: Command Injection
- Severity: High
- Confidence: High
- Location: `lib/ansible/plugins/lookup/pipe.py:68`
- Scanner: multi-scanner

```text
p = subprocess.Popen(term, cwd=self._loader.get_basedir(), shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
```

Scanner evidence: rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location.

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/lookup/pipe.py:68 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/lookup/pipe.py:68 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.subprocess-shell-true.subprocess-shell-true` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. 发现危险动态执行函数

- Finding ID: `b65979cd4c69`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: High
- Location: `lib/ansible/plugins/strategy/__init__.py:1202`
- Scanner: multi-scanner

```text
return eval(args, globals(), self.scope)
```

Scanner evidence: rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.eval-detected.eval-detected` matched this code location.

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/strategy/__init__.py:1202 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.eval-detected.eval-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/strategy/__init__.py:1202 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.eval-detected.eval-detected` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. 发现危险动态执行函数

- Finding ID: `0742469f5a22`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: High
- Location: `lib/ansible/plugins/strategy/__init__.py:1225`
- Scanner: multi-scanner

```text
exec(code, globals(), self.scope)
```

Scanner evidence: rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location.

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/strategy/__init__.py:1225 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/strategy/__init__.py:1225 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. 发现危险动态执行函数

- Finding ID: `6bf0e3e15b9c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: High
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:583`
- Scanner: multi-scanner

```text
exec(code_obj, module.__dict__)
```

Scanner evidence: rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location.

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/utils/collection_loader/_collection_finder.py:583 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:583 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. 发现危险动态执行函数

- Finding ID: `c074ccedc3c1`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: High
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:614`
- Scanner: multi-scanner

```text
exec(code_obj, module.__dict__)
```

Scanner evidence: rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location.

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/utils/collection_loader/_collection_finder.py:614 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:614 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.audit.exec-detected.exec-detected` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. 使用弱加密算法或不安全哈希

- Finding ID: `895affec761c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/cli/scripts/ansible_connection_cli_stub.py:47`
- Scanner: multi-scanner

```text
if data_hash != hashlib.sha1(data).hexdigest():
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/cli/scripts/ansible_connection_cli_stub.py:47 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/cli/scripts/ansible_connection_cli_stub.py:47 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：byte_stream(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：byte_stream(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：lock_path(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. 使用弱加密算法或不安全哈希

- Finding ID: `dd9fdbb4f91d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/module_utils/connection.py:63`
- Scanner: multi-scanner

```text
data_hash = to_bytes(hashlib.sha1(src).hexdigest())
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/module_utils/connection.py:63 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/module_utils/connection.py:63 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. 使用弱加密算法或不安全哈希

- Finding ID: `a51de611633a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/plugins/connection/ssh.py:605`
- Scanner: multi-scanner

```text
m = hashlib.sha1()
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/connection/ssh.py:605 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/connection/ssh.py:605 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. 使用弱加密算法或不安全哈希

- Finding ID: `837a16a77430`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/plugins/inventory/__init__.py:314`
- Scanner: multi-scanner

```text
m = hashlib.sha1()
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/inventory/__init__.py:314 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/inventory/__init__.py:314 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. 使用弱加密算法或不安全哈希

- Finding ID: `9955b34d9372`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/plugins/inventory/__init__.py:318`
- Scanner: multi-scanner

```text
n = hashlib.sha1()
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/inventory/__init__.py:318 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/inventory/__init__.py:318 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. 使用弱加密算法或不安全哈希

- Finding ID: `1d87a1f2bd10`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/plugins/lookup/password.py:271`
- Scanner: multi-scanner

```text
lockfile_name = to_bytes("%s.ansible_lockfile" % hashlib.sha1(b_path).hexdigest())
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/plugins/lookup/password.py:271 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/plugins/lookup/password.py:271 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. 使用弱加密算法或不安全哈希

- Finding ID: `ffec313c660c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/vars/manager.py:85`
- Scanner: multi-scanner

```text
self._omit_token = '__omit_place_holder__%s' % sha1(os.urandom(64)).hexdigest()
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/vars/manager.py:85 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/vars/manager.py:85 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. 使用弱加密算法或不安全哈希

- Finding ID: `e864cf3c7372`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: High
- Location: `lib/ansible/vars/manager.py:128`
- Scanner: multi-scanner

```text
self._omit_token = data.get('omit_token', '__omit_place_holder__%s' % sha1(os.urandom(64)).hexdigest())
```

Scanner evidence: rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 | semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location.

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/vars/manager.py:128 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | multi-scanner | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/vars/manager.py:128 |
| multi-scanner | algorithm_weakness | Supported | low | rule-based-scanner: 规则 `weak-cryptography` 命中了高风险代码模式。 \| semgrep: Semgrep rule `python.lang.security.insecure-hash-algorithms.insecure-hash-algorithm-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. Python 命令执行参数可能可控

- Finding ID: `1c1cbb0e17b8`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/azp/incidental.py:312`
- Scanner: rule-based-scanner

```text
return subprocess.check_output([self.git] + command, cwd=self.path)
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/azp/incidental.py:312 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/azp/incidental.py:312 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. SQL 查询通过 f-string 插值构造

- Finding ID: `c69237cd09c7`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/create_deprecation_bug_reports.py:129`
- Scanner: rule-based-scanner

```text
summary=f'The config option `{self.config}` should be removed from `{self.path}`. It was scheduled for removal in {self.version}.',
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/create_deprecation_bug_reports.py:129 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/create_deprecation_bug_reports.py:129 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. SQL 查询通过 f-string 插值构造

- Finding ID: `dad63cec7cbc`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/create_deprecation_bug_reports.py:163`
- Scanner: rule-based-scanner

```text
title=f'Update bundled {self.package} to {self.new_version}',
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/create_deprecation_bug_reports.py:163 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/create_deprecation_bug_reports.py:163 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. SQL 查询通过 f-string 插值构造

- Finding ID: `d86bc8506802`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/create_deprecation_bug_reports.py:164`
- Scanner: rule-based-scanner

```text
summary=f'Update the bundled package [{self.package}]({self.link}) from `{self.old_version}` to `{self.new_version}`.',
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/create_deprecation_bug_reports.py:164 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/create_deprecation_bug_reports.py:164 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. Avoiding SQL string concatenation: untrusted input concatenated with raw SQL query can result in SQL Injection. In order to execute raw query safely, prepared statement should be used. SQLAlchemy provides TextualSQL to easily used prepared statement with named parameters. For complex SQL composition, use SQL Expression Language or Schema Definition Language. In most cases, SQLAlchemy ORM will be a better option.

- Finding ID: `8fcbfccc36b4`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `hacking/report.py:200`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. | semgrep: Semgrep rule `python.lang.security.audit.formatted-sql-query.formatted-sql-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | hacking/report.py:200 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. \| semgrep: Semgrep rule `python.lang.security.audit.formatted-sql-query.formatted-sql-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/report.py:201 中 `create_table` 将 name 传入 `cursor.execute`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | hacking/report.py:200 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. \| semgrep: Semgrep rule `python.lang.security.audit.formatted-sql-query.formatted-sql-query` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/report.py:200 中 `create_table` 将 name 传入 `cursor.execute`。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/report.py:201 中 `create_table` 将 name 传入 `cursor.execute`。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. Avoiding SQL string concatenation: untrusted input concatenated with raw SQL query can result in SQL Injection. In order to execute raw query safely, prepared statement should be used. SQLAlchemy provides TextualSQL to easily used prepared statement with named parameters. For complex SQL composition, use SQL Expression Language or Schema Definition Language. In most cases, SQLAlchemy ORM will be a better option.

- Finding ID: `4542d3326229`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: High
- Confidence: Medium
- Location: `hacking/report.py:201`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. | semgrep: Semgrep rule `python.lang.security.audit.formatted-sql-query.formatted-sql-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | hacking/report.py:201 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. \| semgrep: Semgrep rule `python.lang.security.audit.formatted-sql-query.formatted-sql-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/report.py:201 中 `create_table` 将 name 传入 `cursor.execute`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | hacking/report.py:201 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query` matched this code location. \| semgrep: Semgrep rule `python.lang.security.audit.formatted-sql-query.formatted-sql-query` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/report.py:200 中 `create_table` 将 name 传入 `cursor.execute`。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：name(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/report.py:201 中 `create_table` 将 name 传入 `cursor.execute`。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. Python 命令执行参数可能可控

- Finding ID: `51e8d8cb3fc0`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/test-module.py:182`
- Scanner: rule-based-scanner

```text
os.system("chmod +x %s" % modfile)
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/test-module.py:182 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：modfile(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/test-module.py:182 中 `ansiballz_setup` 将 modfile 传入 `os.system`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/test-module.py:182 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：modfile(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/test-module.py:182 中 `ansiballz_setup` 将 modfile 传入 `os.system`。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. Python 命令执行参数可能可控

- Finding ID: `2385560bd8b2`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/test-module.py:227`
- Scanner: rule-based-scanner

```text
os.system("chmod +x %s" % modfile)
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/test-module.py:227 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：modfile(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/test-module.py:227 中 `runtest` 将 modfile 传入 `os.system`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/test-module.py:227 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：modfile(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/test-module.py:227 中 `runtest` 将 modfile 传入 `os.system`。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. Python 命令执行参数可能可控

- Finding ID: `62c74995e70d`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/update-sanity-requirements.py:50`
- Scanner: rule-based-scanner

```text
pip_freeze = subprocess.run(pip + ['freeze'], env=env, check=True, capture_output=True, text=True)
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/update-sanity-requirements.py:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/update-sanity-requirements.py:50 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. Python 命令执行参数可能可控

- Finding ID: `62938641e935`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/update-sanity-requirements.py:55`
- Scanner: rule-based-scanner

```text
subprocess.run(pip + ['install', 'wheel'], env=env, check=True)  # make bdist_wheel available during pip install
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/update-sanity-requirements.py:55 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/update-sanity-requirements.py:56 中 `freeze_requirements` 将 self 传入 `subprocess.run`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/update-sanity-requirements.py:55 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/update-sanity-requirements.py:56 中 `freeze_requirements` 将 self 传入 `subprocess.run`。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. Python 命令执行参数可能可控

- Finding ID: `97ff8ca698b0`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/update-sanity-requirements.py:56`
- Scanner: rule-based-scanner

```text
subprocess.run(pip + ['install', '-r', self.source_path], env=env, check=True)
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/update-sanity-requirements.py:56 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Supported | data-flow-agent | hacking/update-sanity-requirements.py:56 中 `freeze_requirements` 将 self 传入 `subprocess.run`。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/update-sanity-requirements.py:56 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | propagation | Supported | low | hacking/update-sanity-requirements.py:56 中 `freeze_requirements` 将 self 传入 `subprocess.run`。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. Python 命令执行参数可能可控

- Finding ID: `cc719aa6f0d4`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `hacking/update-sanity-requirements.py:63`
- Scanner: rule-based-scanner

```text
pip_freeze = subprocess.run(pip + ['freeze'] + freeze_options, env=env, check=True, capture_output=True, text=True)
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/update-sanity-requirements.py:63 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/update-sanity-requirements.py:63 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. shell=True 的子进程调用可能使用 f-string 拼接命令

- Finding ID: `51d862ce4935`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/cli/__init__.py:511`
- Scanner: multi-scanner

```text
p = subprocess.Popen('less --version', shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
```

Scanner evidence: rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 | rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | lib/ansible/cli/__init__.py:511 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | lib/ansible/cli/__init__.py:511 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `python-shell-command-fstring` 命中了高风险代码模式。 \| rule-based-scanner: 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. Found 'importlib.resources', which is a module only available on Python 3.7+. This does not work in lower versions, and therefore is not backwards compatible. Use importlib_resources instead for older Python versions.

- Finding ID: `63a778384623`
- Category: compatibility
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/compat/importlib_resources.py:19`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.compatibility.python37.python37-compatibility-importlib2` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/compat/importlib_resources.py:19 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.compatibility.python37.python37-compatibility-importlib2` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/compat/importlib_resources.py:19 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.compatibility.python37.python37-compatibility-importlib2` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. 使用了 shell=True 的子进程调用

- Finding ID: `4d056dddcc56`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/executor/powershell/module_manifest.py:79`
- Scanner: rule-based-scanner

```text
def scan_module(self, module_data, fqn=None, wrapper=False, powershell=True):
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/executor/powershell/module_manifest.py:79 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/executor/powershell/module_manifest.py:79 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. 使用了 shell=True 的子进程调用

- Finding ID: `24b875252898`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/executor/powershell/module_manifest.py:162`
- Scanner: rule-based-scanner

```text
self.scan_module(b_data, wrapper=True, powershell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/executor/powershell/module_manifest.py:162 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/executor/powershell/module_manifest.py:162 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. SQL 查询通过 f-string 插值构造

- Finding ID: `e8699bb536a6`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/galaxy/collection/gpg.py:41`
- Scanner: rule-based-scanner

```text
f"Failed to get signature for collection verification from '{source}': {e}"
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/galaxy/collection/gpg.py:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/galaxy/collection/gpg.py:41 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. the `encoding` argument to Popen is only available on Python 3.6+

- Finding ID: `18da169ad9b4`
- Category: compatibility
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/galaxy/collection/gpg.py:73`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.compatibility.python36.python36-compatibility-Popen2` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/galaxy/collection/gpg.py:73 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.compatibility.python36.python36-compatibility-Popen2` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/galaxy/collection/gpg.py:73 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.compatibility.python36.python36-compatibility-Popen2` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. 使用了 shell=True 的子进程调用

- Finding ID: `02bfa4ab5be9`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/basic.py:1945`
- Scanner: rule-based-scanner

```text
shell = True
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/basic.py:1945 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/basic.py:1945 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. Python 命令执行参数可能可控

- Finding ID: `c8e615cedae8`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/common/respawn.py:62`
- Scanner: rule-based-scanner

```text
rc = subprocess.call([interpreter_path, '-c', 'import {0}'.format(module_name)])
```

Scanner evidence: 规则 `python-command-injection` 命中了高风险代码模式。

Recommendation: 避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/common/respawn.py:62 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-command-injection` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/common/respawn.py:62 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-command-injection` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. 使用了 shell=True 的子进程调用

- Finding ID: `84d8301a8767`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/aix.py:168`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command(cmd, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/aix.py:168 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/aix.py:168 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. 使用了 shell=True 的子进程调用

- Finding ID: `e8d95b8eb861`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:59`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("ioscan -FkCprocessor | wc -l", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:59 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:59 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. 使用了 shell=True 的子进程调用

- Finding ID: `77d03d9907f1`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:64`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep 'Number of CPUs'", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:64 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:64 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. 使用了 shell=True 的子进程调用

- Finding ID: `b6bc94c776ad`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:67`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep 'processor family'", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:67 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. 使用了 shell=True 的子进程调用

- Finding ID: `2102ea9abc0e`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:70`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("ioscan -FkCprocessor | wc -l", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:70 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:70 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. 使用了 shell=True 的子进程调用

- Finding ID: `1bf315e210f7`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:74`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep core | wc -l", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:74 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:74 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. 使用了 shell=True 的子进程调用

- Finding ID: `af7ef4a7191d`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:76`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep Intel", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:76 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:76 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. 使用了 shell=True 的子进程调用

- Finding ID: `02616cdbc01e`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:79`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/sbin/psrset | grep LCPU", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:79 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:79 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. 使用了 shell=True 的子进程调用

- Finding ID: `d3e00362f0a6`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:85`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep logical", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:85 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. 使用了 shell=True 的子进程调用

- Finding ID: `f836c12e1209`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:94`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep Intel |cut -d' ' -f4-", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:94 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. 使用了 shell=True 的子进程调用

- Finding ID: `2aff09f0ce95`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:97`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | egrep 'socket[s]?$' | tail -1", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:97 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:97 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. 使用了 shell=True 的子进程调用

- Finding ID: `903d97be8d6e`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:99`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep -e '[0-9] core' | tail -1", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:99 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:99 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. 使用了 shell=True 的子进程调用

- Finding ID: `20b8b564c17f`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:101`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep Intel", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:101 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:101 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. 使用了 shell=True 的子进程调用

- Finding ID: `954000059cc9`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:111`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/bin/vmstat | tail -1", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:111 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:111 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. 使用了 shell=True 的子进程调用

- Finding ID: `ff9b4e5230b7`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:124`
- Scanner: rule-based-scanner

```text
use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:124 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. 使用了 shell=True 的子进程调用

- Finding ID: `95e5b06fbc55`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:129`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo | grep Memory", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:129 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:129 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. 使用了 shell=True 的子进程调用

- Finding ID: `8e04f3dfeca0`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:134`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/sbin/swapinfo -m -d -f | egrep '^dev|^fs'", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:134 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:134 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. 使用了 shell=True 的子进程调用

- Finding ID: `3cb81a511628`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:152`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo |grep -i 'Firmware revision' | grep -v BMC", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:152 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:152 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. 使用了 shell=True 的子进程调用

- Finding ID: `53392af4e31f`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/hardware/hpux.py:154`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command("/usr/contrib/bin/machinfo |grep -i 'Machine serial number' ", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/hardware/hpux.py:154 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/hardware/hpux.py:154 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. 使用了 shell=True 的子进程调用

- Finding ID: `e563f017e96d`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/system/distribution.py:594`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command(r"/usr/sbin/swlist |egrep 'HPUX.*OE.*[AB].[0-9]+\.[0-9]+'", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/system/distribution.py:594 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/system/distribution.py:594 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. 使用了 shell=True 的子进程调用

- Finding ID: `a588b9b01e5d`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/facts/system/service_mgr.py:90`
- Scanner: rule-based-scanner

```text
rc, proc_1, err = module.run_command("ps -p 1 -o comm|tail -n 1", use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/facts/system/service_mgr.py:90 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/facts/system/service_mgr.py:90 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. 发现危险动态执行函数

- Finding ID: `e47472395e66`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/module_utils/six/__init__.py:746`
- Scanner: rule-based-scanner

```text
exec("""exec _code_ in _globs_, _locs_""")
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/six/__init__.py:746 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/six/__init__.py:746 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `dangerous-eval` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. 使用了 shell=True 的子进程调用

- Finding ID: `559580e33d50`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/cron.py:273`
- Scanner: rule-based-scanner

```text
(rc, out, err) = self.module.run_command(self._read_user_execute(), use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/cron.py:273 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/cron.py:273 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. 使用了 shell=True 的子进程调用

- Finding ID: `e9041732cc2f`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/cron.py:324`
- Scanner: rule-based-scanner

```text
(rc, out, err) = self.module.run_command(self._write_execute(path), use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/cron.py:324 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/cron.py:324 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. 疑似硬编码密钥或口令

- Finding ID: `e3a5d83bbb72`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/expect.py:97`
- Scanner: rule-based-scanner

```text
(?i)password: "MySekretPa$$word"
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/expect.py:97 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/expect.py:97 |
| rule-based-scanner | secret_shape | Supported | low | 规则 `hardcoded-secret-generic` 命中了高风险代码模式。 |
| rule-based-scanner | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. 使用了 shell=True 的子进程调用

- Finding ID: `e6e71f376749`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/hostname.py:419`
- Scanner: rule-based-scanner

```text
rc, out, err = self.module.run_command(cmd, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/hostname.py:419 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/hostname.py:419 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. 使用了 shell=True 的子进程调用

- Finding ID: `a28b82219f59`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/package_facts.py:429`
- Scanner: rule-based-scanner

```text
rc, out, err = module.run_command(' '.join([self._cli, '-Iv', '|', 'xargs', '-n', '1024', 'qatom']), use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/package_facts.py:429 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/package_facts.py:429 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. 使用了 shell=True 的子进程调用

- Finding ID: `255807afe67e`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/rpm_key.py:212`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command(cmd, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/rpm_key.py:212 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/rpm_key.py:212 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. 使用了 shell=True 的子进程调用

- Finding ID: `3bd045cd4c87`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:152`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command('%s' % self.chkconfig_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:152 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:152 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. 使用了 shell=True 的子进程调用

- Finding ID: `5c99099095da`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:166`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command('%s -l --allservices' % self.chkconfig_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:166 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:166 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. 使用了 shell=True 的子进程调用

- Finding ID: `e73f1c6af9d3`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:169`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command('%s --list' % self.chkconfig_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:169 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:169 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. 使用了 shell=True 的子进程调用

- Finding ID: `cbbfdeb36615`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:179`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command('%s %s status' % (self.service_path, service_name), use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:179 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:179 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. 使用了 shell=True 的子进程调用

- Finding ID: `a7ef83bd181b`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:198`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command("%s -a -s -m 2>&1 | grep '^ ' | tr -d '[]'" % self.rc_status_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:198 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:198 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. 使用了 shell=True 的子进程调用

- Finding ID: `3aa0bd20a9ea`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:199`
- Scanner: rule-based-scanner

```text
rc_u, stdout_u, stderr_u = self.module.run_command("%s show -v 2>&1 | grep '|'" % self.rc_update_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:199 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:199 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. 使用了 shell=True 的子进程调用

- Finding ID: `f9a913231aeb`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:261`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command("%s list-units --no-pager --type service --all" % systemctl_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:261 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:261 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. 使用了 shell=True 的子进程调用

- Finding ID: `1b285d522b5c`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:289`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command("%s list-unit-files --no-pager --type service --all" % systemctl_path, use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:289 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:289 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. 使用了 shell=True 的子进程调用

- Finding ID: `b3fdc7875e2b`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/modules/service_facts.py:300`
- Scanner: rule-based-scanner

```text
rc, stdout, stderr = self.module.run_command("%s show %s --property=ActiveState" % (systemctl_path, service_name), use_unsafe_shell=True)
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/service_facts.py:300 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/service_facts.py:300 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. SQL 查询通过 f-string 插值构造

- Finding ID: `e9aad4261d3b`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/plugins/loader.py:1328`
- Scanner: rule-based-scanner

```text
display.debug(f'Jinja plugin {target_name} from {p_map._original_path} skipped; '
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/loader.py:1328 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/loader.py:1328 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. SQL 查询通过 f-string 插值构造

- Finding ID: `74100f1dbb87`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/plugins/loader.py:1329`
- Scanner: rule-based-scanner

```text
f'shadowed by plugin from {existing_plugin._original_path})')
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/loader.py:1329 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/loader.py:1329 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. 使用了 shell=True 的子进程调用

- Finding ID: `8067c73edcf2`
- Category: Command Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/plugins/lookup/pipe.py:22`
- Scanner: rule-based-scanner

```text
- Pipe lookup internally invokes Popen with shell=True (this is required and intentional).
```

Scanner evidence: 规则 `python-shell-true-usage` 命中了高风险代码模式。

Recommendation: 避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/lookup/pipe.py:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/lookup/pipe.py:22 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-shell-true-usage` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. execute() 调用使用了字符串拼接的 SQL

- Finding ID: `1b4f757669e9`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `lib/ansible/plugins/strategy/__init__.py:1237`
- Scanner: rule-based-scanner

```text
self.execute(line)
```

Scanner evidence: 规则 `python-sql-execute-concat` 命中了高风险代码模式。

Recommendation: 使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/strategy/__init__.py:1237 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/strategy/__init__.py:1237 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-execute-concat` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. SQL 查询通过 f-string 插值构造

- Finding ID: `8dc045d2ff7e`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `packaging/release.py:444`
- Scanner: rule-based-scanner

```text
display.warning(f"Using version {version} by stripping the post release suffix from version {original_version}.")
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packaging/release.py:444 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packaging/release.py:444 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. SQL 查询通过 f-string 插值构造

- Finding ID: `1d70e4dc7d85`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `packaging/release.py:612`
- Scanner: rule-based-scanner

```text
raise ApplicationError(f"Found multiple candidates for the remote from which '{fork_remote_name}' was forked from: {', '.join(ansible_remote_names)}")
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packaging/release.py:612 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packaging/release.py:612 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. SQL 查询通过 f-string 插值构造

- Finding ID: `ee7e23bc7520`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `packaging/release.py:616`
- Scanner: rule-based-scanner

```text
display.show(f"Detected '{upstream_remote_name}' as the remote from which '{fork_remote_name}' was forked from.")
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packaging/release.py:616 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packaging/release.py:616 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. SQL 查询通过 f-string 插值构造

- Finding ID: `0bee0cef5a70`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `packaging/release.py:889`
- Scanner: rule-based-scanner

```text
raise RuntimeError(f"Failed to get {version} from PyPI: {ex}") from ex
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packaging/release.py:889 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packaging/release.py:889 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. SQL 查询通过 f-string 插值构造

- Finding ID: `c68f1160dd2a`
- Category: SQL Injection
- Severity: High
- Confidence: Medium
- Location: `packaging/release.py:1454`
- Scanner: rule-based-scanner

```text
title=f"Update Ansible release version to v{version}.",
```

Scanner evidence: 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。

Recommendation: 使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | packaging/release.py:1454 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | packaging/release.py:1454 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `python-sql-fstring-formatting` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. Detected a dynamic value being used with urllib. urllib supports 'file://' schemes, so a dynamic value controlled by a malicious actor may allow them to read arbitrary files. Audit uses of urllib calls to ensure user data cannot control the URLs, or consider using the 'requests' library instead.

- Finding ID: `d68cfc5be549`
- Category: CWE-939: Improper Authorization in Handler for Custom URL Scheme
- Severity: Medium
- Confidence: Medium
- Location: `.azure-pipelines/scripts/publish-codecov.py:81`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.dynamic-urllib-use-detected.dynamic-urllib-use-detected` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .azure-pipelines/scripts/publish-codecov.py:81 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.dynamic-urllib-use-detected.dynamic-urllib-use-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：url(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .azure-pipelines/scripts/publish-codecov.py:81 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.dynamic-urllib-use-detected.dynamic-urllib-use-detected` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：codecov_bin(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：dest(function_parameter), flags(function_parameter), url(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：url(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `7e1a04c98767`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/cli/doc.py:635`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/cli/doc.py:635 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：text(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/cli/doc.py:635 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：coll_filter(function_parameter), plugin_type(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：plugin_type(function_parameter), coll_filter(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：text(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. 安全场景使用不安全随机数生成器

- Finding ID: `a633c74e803e`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/cli/pull.py:144`
- Scanner: rule-based-scanner

```text
secs = random.randint(0, int(options.sleep))
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/cli/pull.py:144 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/cli/pull.py:144 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：args(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：self(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. 安全场景使用不安全随机数生成器

- Finding ID: `dc07998a693e`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/executor/powershell/module_manifest.py:322`
- Scanner: rule-based-scanner

```text
exec_manifest["async_jid"] = f'j{random.randint(0, 999999999999)}'
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/executor/powershell/module_manifest.py:322 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/executor/powershell/module_manifest.py:322 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：path(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：path(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：path(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. 安全场景使用不安全随机数生成器

- Finding ID: `9fac27280d6a`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/api.py:135`
- Scanner: rule-based-scanner

```text
yield random.randint(0, min(delay_threshold, delay_base * 2 ** retry))
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/api.py:135 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/api.py:135 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 94. Avoid using `cPickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format.

- Finding ID: `9d136612904a`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/connection.py:58`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.deserialization.pickle.avoid-cPickle` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/connection.py:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.deserialization.pickle.avoid-cPickle` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/connection.py:58 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.deserialization.pickle.avoid-cPickle` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 95. Avoid using `cPickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format.

- Finding ID: `2088daf99121`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/connection.py:180`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.deserialization.pickle.avoid-cPickle` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/connection.py:180 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.deserialization.pickle.avoid-cPickle` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/connection.py:180 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.deserialization.pickle.avoid-cPickle` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 96. Avoid using `pickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format.

- Finding ID: `ad962a2e8229`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/service.py:229`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/service.py:229 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/service.py:229 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 97. An insecure SSL version was detected. TLS versions 1.0, 1.1, and all SSL versions are considered weak encryption and are deprecated. Use 'ssl.PROTOCOL_TLSv1_2' or higher.

- Finding ID: `db5dfd3783f7`
- Category: CWE-326: Inadequate Encryption Strength
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/urls.py:150`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.weak-ssl-version.weak-ssl-version` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/urls.py:150 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.weak-ssl-version.weak-ssl-version` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/urls.py:150 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.weak-ssl-version.weak-ssl-version` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 98. 'ssl.wrap_socket()' is deprecated. This function creates an insecure socket without server name indication or hostname matching. Instead, create an SSL context using 'ssl.SSLContext()' and use that to wrap a socket.

- Finding ID: `9a53b901a72c`
- Category: CWE-326: Inadequate Encryption Strength
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/urls.py:573`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/urls.py:573 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/urls.py:573 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 99. The HTTPSConnection API has changed frequently with minor releases of Python. Ensure you are using the API for your version of Python securely. For example, Python 3 versions prior to 3.4.3 will not verify SSL certificates by default. See https://docs.python.org/3/library/http.client.html#http.client.HTTPSConnection for more information.

- Finding ID: `27c9d0df584d`
- Category: CWE-295: Improper Certificate Validation
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/urls.py:616`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.httpsconnection-detected.httpsconnection-detected` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/urls.py:616 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.httpsconnection-detected.httpsconnection-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/urls.py:616 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.httpsconnection-detected.httpsconnection-detected` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 100. The 'ssl' module disables insecure cipher suites by default. Therefore, use of 'set_ciphers()' should only be used when you have very specialized requirements. Otherwise, you risk lowering the security of the SSL channel.

- Finding ID: `0718230c59ad`
- Category: CWE-326: Inadequate Encryption Strength
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/urls.py:1023`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.insecure-transport.ssl.no-set-ciphers.no-set-ciphers` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/urls.py:1023 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.insecure-transport.ssl.no-set-ciphers.no-set-ciphers` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/urls.py:1023 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.insecure-transport.ssl.no-set-ciphers.no-set-ciphers` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 101. 'ssl.wrap_socket()' is deprecated. This function creates an insecure socket without server name indication or hostname matching. Instead, create an SSL context using 'ssl.SSLContext()' and use that to wrap a socket.

- Finding ID: `ab063b21e7d7`
- Category: CWE-326: Inadequate Encryption Strength
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/urls.py:1234`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/urls.py:1234 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/urls.py:1234 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 102. 'ssl.wrap_socket()' is deprecated. This function creates an insecure socket without server name indication or hostname matching. Instead, create an SSL context using 'ssl.SSLContext()' and use that to wrap a socket.

- Finding ID: `e560fa9477bd`
- Category: CWE-326: Inadequate Encryption Strength
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/urls.py:1245`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/module_utils/urls.py:1245 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/module_utils/urls.py:1245 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.ssl-wrap-socket-is-deprecated.ssl-wrap-socket-is-deprecated` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 103. These permissions `0o0755` are widely permissive and grant access to more people than may be necessary. A good default is `0o644` which gives read and write access to yourself and read access to everyone else.

- Finding ID: `3b5510a8645c`
- Category: CWE-276: Incorrect Default Permissions
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/apt.py:442`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.insecure-file-permissions.insecure-file-permissions` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/modules/apt.py:442 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.insecure-file-permissions.insecure-file-permissions` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/modules/apt.py:442 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.insecure-file-permissions.insecure-file-permissions` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 104. 安全场景使用不安全随机数生成器

- Finding ID: `1a08ef591f3c`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/apt.py:1356`
- Scanner: rule-based-scanner

```text
randomize = random.randint(0, 1000) / 1000.0
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/apt.py:1356 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/apt.py:1356 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 105. 安全场景使用不安全随机数生成器

- Finding ID: `f1c66dfc611b`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/apt_repository.py:738`
- Scanner: rule-based-scanner

```text
randomize = random.randint(0, 1000) / 1000.0
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/apt_repository.py:738 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/apt_repository.py:738 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 106. Found non static data as an index to 'globals()'. This is extremely dangerous because it allows an attacker to execute arbitrary code on the system. Refactor your code not to use 'globals()'.

- Finding ID: `2747785e718a`
- Category: CWE-96: Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/hostname.py:626`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.dangerous-globals-use.dangerous-globals-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/modules/hostname.py:626 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.dangerous-globals-use.dangerous-globals-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/modules/hostname.py:626 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.dangerous-globals-use.dangerous-globals-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 107. 安全场景使用不安全随机数生成器

- Finding ID: `a550ec06d8ed`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/parsing/vault/__init__.py:793`
- Scanner: rule-based-scanner

```text
chunk_len = random.randint(max_chunk_len // 2, max_chunk_len)
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/parsing/vault/__init__.py:793 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/parsing/vault/__init__.py:793 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 108. 安全场景使用不安全随机数生成器

- Finding ID: `820412db1fa5`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/action/__init__.py:1140`
- Scanner: rule-based-scanner

```text
async_jid = f'j{random.randint(0, 999999999999)}'
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/action/__init__.py:1140 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/action/__init__.py:1140 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 109. 安全场景使用不安全随机数生成器

- Finding ID: `1b8dd85d72b8`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/action/reboot.py:303`
- Scanner: rule-based-scanner

```text
random_int = random.randint(0, 1000) / 1000
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/action/reboot.py:303 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/action/reboot.py:303 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 110. 安全场景使用不安全随机数生成器

- Finding ID: `487e1d52f34a`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/filter/core.py:232`
- Scanner: rule-based-scanner

```text
def rand(environment, end, start=None, step=None, seed=None):
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/filter/core.py:232 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/filter/core.py:232 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 111. 安全场景使用不安全随机数生成器

- Finding ID: `9707911a8f72`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/shell/__init__.py:86`
- Scanner: rule-based-scanner

```text
return 'ansible-tmp-%s-%s-%s' % (time.time(), os.getpid(), random.randint(0, 2**48))
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/shell/__init__.py:86 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/shell/__init__.py:86 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 112. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `9eb4980c8e2a`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:851`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:851 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:851 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 113. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `a6e7a6d8e24f`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:909`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:909 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:909 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 114. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `a3660d58e57c`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:924`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:924 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:924 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 115. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `fb98e826abea`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:1120`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:1120 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:1120 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 116. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `167fcade6a66`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:1133`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:1133 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:1133 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 117. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `aab412471b42`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:1183`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:1183 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:1183 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 118. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `7e1ada785685`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:1225`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:1225 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:1225 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 119. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `ddcef306aec8`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/collection_loader/_collection_finder.py:1304`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/collection_loader/_collection_finder.py:1304 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/collection_loader/_collection_finder.py:1304 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 120. Avoid using `pickle`, which is known to lead to code execution vulnerabilities. When unpickling, the serialized data could be manipulated to run arbitrary code. Instead, consider serializing the relevant data as JSON or a similar text-based serialization format.

- Finding ID: `30f12b098bdb`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/jsonrpc.py:87`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/utils/jsonrpc.py:87 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/utils/jsonrpc.py:87 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.deserialization.pickle.avoid-pickle` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 121. 安全场景使用不安全随机数生成器

- Finding ID: `2749814e2256`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/vars.py:42`
- Scanner: rule-based-scanner

```text
random_int = ("%08x" % random.randint(0, _MAXSIZE))[:8]
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/utils/vars.py:42 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/utils/vars.py:42 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 122. Found non static data as an index to 'globals()'. This is extremely dangerous because it allows an attacker to execute arbitrary code on the system. Refactor your code not to use 'globals()'.

- Finding ID: `75f5a733eff6`
- Category: CWE-96: Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/vars/manager.py:298`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.dangerous-globals-use.dangerous-globals-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/ansible/vars/manager.py:298 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.dangerous-globals-use.dangerous-globals-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | lib/ansible/vars/manager.py:298 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.dangerous-globals-use.dangerous-globals-use` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 123. Detected direct use of jinja2. If not done properly, this may bypass HTML escaping which opens up the application to cross-site scripting (XSS) vulnerabilities. Prefer using the Flask method 'render_template()' and templates with a '.html' extension in order to prevent XSS.

- Finding ID: `ac9db7a986fd`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `packaging/cli-doc/build.py:106`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | packaging/cli-doc/build.py:106 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | packaging/cli-doc/build.py:106 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 124. Detected direct use of jinja2. If not done properly, this may bypass HTML escaping which opens up the application to cross-site scripting (XSS) vulnerabilities. Prefer using the Flask method 'render_template()' and templates with a '.html' extension in order to prevent XSS.

- Finding ID: `3cd822bb85c9`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `packaging/cli-doc/build.py:108`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | packaging/cli-doc/build.py:108 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | packaging/cli-doc/build.py:108 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 125. Untrusted user input in `importlib.import_module()` function allows an attacker to load arbitrary code. Avoid dynamic values in `importlib.import_module()` or use a whitelist to prevent running untrusted code.

- Finding ID: `e15bac6bd9fb`
- Category: CWE-706: Use of Incorrectly-Resolved Name or Reference
- Severity: Medium
- Confidence: Medium
- Location: `packaging/cli-doc/build.py:141`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | packaging/cli-doc/build.py:141 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | packaging/cli-doc/build.py:141 |
| semgrep | risky_sink | Supported | low | Semgrep rule `python.lang.security.audit.non-literal-import.non-literal-import` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 126. 使用弱加密算法或不安全哈希

- Finding ID: `8393e2de412a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/basic.py:1580`
- Scanner: rule-based-scanner

```text
def md5(self, filename):
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/basic.py:1580 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/basic.py:1580 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 127. 使用弱加密算法或不安全哈希

- Finding ID: `0bc5609be9b3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/module_utils/basic.py:1595`
- Scanner: rule-based-scanner

```text
def sha1(self, filename):
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/module_utils/basic.py:1595 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/module_utils/basic.py:1595 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 128. 使用弱加密算法或不安全哈希

- Finding ID: `b38510b05b21`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/assemble.py:242`
- Scanner: rule-based-scanner

```text
path_hash = module.sha1(path)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/assemble.py:242 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/assemble.py:242 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 129. 使用弱加密算法或不安全哈希

- Finding ID: `e7a55f1d2b0e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/assemble.py:247`
- Scanner: rule-based-scanner

```text
pathmd5 = module.md5(path)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/assemble.py:247 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/assemble.py:247 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 130. 使用弱加密算法或不安全哈希

- Finding ID: `c4c6f34ff40d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/assemble.py:253`
- Scanner: rule-based-scanner

```text
dest_hash = module.sha1(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/assemble.py:253 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/assemble.py:253 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 131. 使用弱加密算法或不安全哈希

- Finding ID: `8c5180ff50dd`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/copy.py:587`
- Scanner: rule-based-scanner

```text
checksum_src = module.sha1(src)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/copy.py:587 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/copy.py:587 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 132. 使用弱加密算法或不安全哈希

- Finding ID: `24f291dd6dad`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/copy.py:592`
- Scanner: rule-based-scanner

```text
md5sum_src = module.md5(src)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/copy.py:592 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/copy.py:592 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 133. 使用弱加密算法或不安全哈希

- Finding ID: `e2ba97f1e514`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/copy.py:645`
- Scanner: rule-based-scanner

```text
checksum_dest = module.sha1(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/copy.py:645 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/copy.py:645 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 134. 使用弱加密算法或不安全哈希

- Finding ID: `74ee96d8382a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/find.py:493`
- Scanner: rule-based-scanner

```text
r['checksum'] = module.sha1(fsname)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/find.py:493 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/find.py:493 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 135. 使用弱加密算法或不安全哈希

- Finding ID: `2a73734fc035`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/find.py:514`
- Scanner: rule-based-scanner

```text
r['checksum'] = module.sha1(fsname)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/find.py:514 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/find.py:514 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 136. 使用弱加密算法或不安全哈希

- Finding ID: `e651daa68cf2`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/get_url.py:638`
- Scanner: rule-based-scanner

```text
result['checksum_src'] = module.sha1(tmpsrc)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/get_url.py:638 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/get_url.py:638 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 137. 使用弱加密算法或不安全哈希

- Finding ID: `a4b625ac9c7a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/get_url.py:649`
- Scanner: rule-based-scanner

```text
result['checksum_dest'] = module.sha1(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/get_url.py:649 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/get_url.py:649 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 138. 使用弱加密算法或不安全哈希

- Finding ID: `c532828bb2e9`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/get_url.py:696`
- Scanner: rule-based-scanner

```text
result['md5sum'] = module.md5(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/get_url.py:696 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/get_url.py:696 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 139. 使用弱加密算法或不安全哈希

- Finding ID: `10a44362c7c2`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/stat.py:524`
- Scanner: rule-based-scanner

```text
output['md5'] = module.md5(b_path)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/stat.py:524 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/stat.py:524 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 140. 使用弱加密算法或不安全哈希

- Finding ID: `357fe9c13158`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/uri.py:493`
- Scanner: rule-based-scanner

```text
checksum_src = module.sha1(tmpsrc)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/uri.py:493 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/uri.py:493 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 141. 使用弱加密算法或不安全哈希

- Finding ID: `3440de12bc3e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/modules/uri.py:494`
- Scanner: rule-based-scanner

```text
checksum_dest = module.sha1(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/uri.py:494 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/uri.py:494 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 142. 文件路径可能由外部输入控制

- Finding ID: `97d6d02ce5a3`
- Category: Path Traversal
- Severity: Medium
- Confidence: Low
- Location: `lib/ansible/modules/yum_repository.py:558`
- Scanner: rule-based-scanner

```text
with open(self.params['dest'], 'w') as fd:
```

Scanner evidence: 规则 `path-traversal-user-input` 命中了高风险代码模式。

Recommendation: 将用户输入限制在固定目录内，规范化路径并拒绝 `..` 等路径穿越片段。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/modules/yum_repository.py:558 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `path-traversal-user-input` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/modules/yum_repository.py:558 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `path-traversal-user-input` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 143. 使用弱加密算法或不安全哈希

- Finding ID: `901ac8cab9d0`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/action/fetch.py:184`
- Scanner: rule-based-scanner

```text
new_md5 = md5(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/action/fetch.py:184 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/action/fetch.py:184 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 144. 使用弱加密算法或不安全哈希

- Finding ID: `d8df2e482d33`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/action/fetch.py:199`
- Scanner: rule-based-scanner

```text
local_md5 = md5(dest)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/action/fetch.py:199 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/action/fetch.py:199 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 145. 使用弱加密算法或不安全哈希

- Finding ID: `3227de0a558c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/connection/psrp.py:572`
- Scanner: rule-based-scanner

```text
sha1_hash = sha1()
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/connection/psrp.py:572 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/connection/psrp.py:572 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 146. 使用弱加密算法或不安全哈希

- Finding ID: `09a5e69121ad`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/plugins/shell/sh.py:73`
- Scanner: rule-based-scanner

```text
u"({0} -c 'import hashlib; BLOCKSIZE = 65536; hasher = hashlib.sha1();{2}afile = open(\"'{1}'\", \"rb\"){2}buf = afile.read(BLOCKSIZE){2}while len(buf) > 0:{2}\thasher.update(buf){2}\tbuf = afile.read(BLOCKSIZE){2}afile.close(){2}print(hasher.hexdigest())' 2>/dev/null)".format(python_interp, shell_escaped_path, self._SHELL_EMBEDDED_PY_EOL),  # NOQA  Python > 2.4 (including python3)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/plugins/shell/sh.py:73 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/plugins/shell/sh.py:73 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 147. 使用弱加密算法或不安全哈希

- Finding ID: `633ca783da30`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `lib/ansible/utils/hashing.py:86`
- Scanner: rule-based-scanner

```text
def md5(filename):
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/ansible/utils/hashing.py:86 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | lib/ansible/utils/hashing.py:86 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 148. 敏感数据可能写入日志或错误响应

- Finding ID: `b55899b489ae`
- Category: Sensitive Data Exposure
- Severity: Medium
- Confidence: Low
- Location: `hacking/backport/backport_of_line_adder.py:237`
- Scanner: rule-based-scanner

```text
print('Go to https://github.com/settings/tokens/new and generate a '
```

Scanner evidence: 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。

Recommendation: 脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | hacking/backport/backport_of_line_adder.py:237 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：pr(function_parameter)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | hacking/backport/backport_of_line_adder.py:237 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `sensitive-data-exposure-log` 命中了高风险代码模式。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：pr(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：pr(function_parameter)。 |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：pr(function_parameter)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
