# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\gitea-main`
- Source files: 2146
- Languages: Go(2044), JavaScript(95), SQL(1), Shell(6)
- Frameworks: Express
- Dependency files: go.mod, go.sum, package-lock.json, package.json, web_src/fomantic/package.json
- Entry points: 0
- Symbols indexed: 500
- Data-flow facts: 9

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 174
- Critical / High: 22
- Priority triage: 1
- Verified / Confirmed: 0
- Rejected: 1
- Filtering statistics: `{"raw": 299, "after_filter": 188, "after_dedup": 177, "security": 174, "quality": 3, "priority": 1, "review": 21, "context": 152}`
- LLM budget record: `{"total_calls": 21, "total_cost_cny": 0.0861, "total_input_tokens": 34486, "total_output_tokens": 8527, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 7, "input_tokens": 5305, "output_tokens": 2428, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 7, "input_tokens": 12594, "output_tokens": 3223, "cost_cny": 0.019}, "deepseek-v4-pro": {"calls": 7, "input_tokens": 16587, "output_tokens": 2876, "cost_cny": 0.0671}}, "by_role": {"xfyun:auditor": {"calls": 7, "input_tokens": 5305, "output_tokens": 2428, "cost_cny": 0.0}, "deepseek:critic": {"calls": 7, "input_tokens": 12594, "output_tokens": 3223, "cost_cny": 0.019}, "deepseek:judge": {"calls": 7, "input_tokens": 16587, "output_tokens": 2876, "cost_cny": 0.0671}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | skipped | 未检索到该项目的审计历史记忆。 |
| recon-agent | repository_analysis | completed | 识别 2146 个源码文件、5 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | completed | 运行时: go / Gogs/Gitea; 启动命令: go run . web; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 174 个候选风险。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=prepared/secret_presence_check |
| evidence-planner | iterative_verification | completed | ae1b92d0e67e: 1 轮迭代，覆盖率 0.60，裁决 Needs Review。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | 8d0c0fb7c528: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=needs_manual_review/Medium |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| llm-auditor-agent | llm_review | completed | target=propagation; cost=medium; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 3add03a8a47b: 3 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 36d8e063ebe9: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | c54ee11ab332: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | a23c7bdc22d2: 3 轮迭代，覆盖率 0.67，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | 75aded61cf49: 1 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，03f426ac00ee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，045693c887d1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a37802ef38a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5098f361c3b0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0206933f46be 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，abc9775f733f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，336c94598c80 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ee33caea56af 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cbf3faf139c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e7963256833 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5209ec8417d8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，818ad85f5634 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e02657570cd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7a032b0a1359 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9c0d73d1d4a7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，17922a488e75 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7d6ff09e9a5b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5dd968b3b44b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3ff92c1381a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，596133f609ca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，72ad03c45e7c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c5a9cbd893ea 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，12fddaa01f79 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3a9bd8778e00 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，09d49740fa4e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，85148d8e29da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae5ea0988992 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d4af3fb8ed84 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c06e89c283a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f402395cc10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9b353f0bcf26 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d033abdc6596 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19b82bf0edbb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e49e4dd52662 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a51dd5e6c7d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，58ba48ca6a98 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1fe250f62032 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b4f2205b6b07 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6e879bc1ea3a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7fee04f5f51 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，04d92a337f30 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c106821921a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ec8d33b6d6bc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c6dd7f51d121 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5ab329109fcc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，405711cdcff9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，002e7403c7e0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2b50cb073d15 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5e2300efe092 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3baca6de998b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，198302225a6f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，01db32afc0cf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1c66c0d4ee2d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2347d5e9b7fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，125d9c58dd11 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，56ae9d0711ef 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9f66288362d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f0597456ef5a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1148e203145c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dd711cd00874 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af8bf4e3c104 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f5188970fb94 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1735b0783e56 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3bc8e12a646a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a09f9ed01c13 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7000ad9db27 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，181f4c70de66 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fece30426bf0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ba0c0041b0a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，410d336508d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4bbd07b8128e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b82e0bd2d581 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0ae41e2a7222 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a553b29fad3c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cd66e6da3393 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，50b1250f1d2c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，adfaf4e4e92d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，af97a2b8eda9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f52ec6802c38 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，05789ad49e60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6abaa0a6b811 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5914c037ee9a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，31a288f2bb20 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，744d7f725ef3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5810f3d3c0de 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f4844eee1a36 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，31f7a173dcec 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，666e6229c133 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，23dc0fd38958 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，70216fc7378a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a1a6897a4684 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5fa684fb2af8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cfad858991a7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f94b4269ece 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9656ebb9e441 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，aa2e2a388a73 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e4d103fec02 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cc3927fef1c4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e7c37e6e16da 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f5bef774c697 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，07301990c2ee 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5335be29a18e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，92fbebced914 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4add404d7f81 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e3d1cf61691d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c9a7c359e4a3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，44caf9babe7c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，69f9f2c4ffc8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，64fdd5740f55 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4a95677be3bc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，42bc3c181d82 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，28542626fb8b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0637081efe3e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2153cecf25a8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f427df9f26d9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6df4a1281c18 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3e9860c36167 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1027ee90c01f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f928b904e092 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9b5f85efa857 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1cefe04835f6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a22d7ee2bb16 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ef7dab8fa79b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb414fbe95de 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cedb608eb619 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，015452d4002d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，974cb0a1d4ed 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8e16b5d1813b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0ca7a9932ec1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ccc9f9f77533 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a16b0a960da3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1a983cb1b154 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，098ca171d592 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b00a8e7ca586 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，23fb35082f50 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3e263455bcb9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e252958fdf1d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，766641916d5a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f148a6ab76eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，32e0b7c6b38e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6ca30ea57e4a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，579ed8dd0765 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d6c99d2b3563 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ecf6dd5cd6eb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，de60214482a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5c18430ed900 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，111ce9662282 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c7e6097db06f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，98cff52fa16f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，878f4511edc6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5a60073cf84e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3abf1cedde0d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6d023125a59a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2f0a099cc838 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e1f0f088d59c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，de39e22014fd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，606d4dc8df06 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，488f74d26f60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b17df6532449 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cb0f1ca048c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5aaa87a111a1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7e77c65e1f30 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f7549696d4db 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c7ea1e7553ba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ff5a4298cc1d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f5fb970e2b05 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，feae02ee4c4d 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 174
- Reviewed findings: 5
- Validation artifacts: 2
- Evidence graphs: 174
- Evidence ledger entries: 379

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 42 | 8.64s | Rule scanner completed with 42 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\gitea\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 199 | 79.98s | Semgrep completed with 199 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\gitea\tool-execution\semgrep-execution.json |
| gitleaks | completed | 58 | 2.29s | Gitleaks completed with 58 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\gitea\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `contrib/pr/checkout.go` | 72 | 疑似泄露密钥：Uncovered a JSON Web Token, which may lead to unauthorized access to web applications and sensitive user data. | Needs Review | 0.60 |
| High | review | CWE-269: Improper Privilege Management | `Dockerfile` | 61 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Rejected | 0.33 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `Dockerfile` | 62 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/serv.go` | 303 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/serv.go` | 308 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `contrib/pr/checkout.go` | 258 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.67 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `modules/git/command.go` | 288 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | Secret Exposure | `modules/log/smtp.go` | 53 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | CWE-667: Improper Locking | `modules/process/manager.go` | 159 | Missing mutex unlock (`pm.mutex` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-667: Improper Locking | `modules/process/manager.go` | 164 | Missing mutex unlock (`pm.mutex` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `modules/process/manager_exec.go` | 52 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-667: Improper Locking | `modules/queue/queue_disk_channel.go` | 188 | Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-667: Improper Locking | `modules/queue/queue_disk_channel.go` | 193 | Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-667: Improper Locking | `modules/queue/unique_queue_disk_channel.go` | 199 | Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-667: Improper Locking | `modules/queue/unique_queue_disk_channel.go` | 226 | Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-667: Improper Locking | `modules/queue/unique_queue_disk_channel.go` | 231 | Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `modules/ssh/ssh.go` | 85 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `routers/api/packages/chef/auth.go` | 209 | `Clean` is not intended to sanitize against path traversal attacks. This function is for finding the shortest path name equivalent to the given input. Using `Clean` to sanitize file reads may expose this application to path traversal attacks, where an attacker could access arbitrary files on the server. To fix this easily, write this: `filepath.FromSlash(path.Clean("/"+strings.Trim(req.URL.Path, "/")))` However, a better solution is using the `SecureJoin` function in the package `filepath-securejoin`. See https://pkg.go.dev/github.com/cyphar/filepath-securejoin#section-readme. | Needs Verification | 0.33 |
| High | review | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `routers/api/packages/chef/auth.go` | 217 | `Clean` is not intended to sanitize against path traversal attacks. This function is for finding the shortest path name equivalent to the given input. Using `Clean` to sanitize file reads may expose this application to path traversal attacks, where an attacker could access arbitrary files on the server. To fix this easily, write this: `filepath.FromSlash(path.Clean("/"+strings.Trim(req.URL.Path, "/")))` However, a better solution is using the `SecureJoin` function in the package `filepath-securejoin`. See https://pkg.go.dev/github.com/cyphar/filepath-securejoin#section-readme. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `services/mailer/mailer.go` | 301 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | Authentication Bypass | `web_src/js/features/org-team.js` | 10 | 硬编码认证凭据或弱比较 | Needs Verification | 0.40 |
| High | review | CWE-321: Use of Hard-coded Cryptographic Key | `contrib/pr/checkout.go` | 72 | JWT token detected | Needs Review | 0.50 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `.npmrc` | 1 | This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/ | Candidate | 0.33 |
| Medium | context | CWE-601: URL Redirection to Untrusted Site ('Open Redirect') | `cmd/web.go` | 75 | An HTTP redirect was found to be crafted from user-input `r`. This can lead to open redirect vulnerabilities, potentially allowing attackers to redirect users to malicious web sites. It is recommend where possible to not allow user-input to craft the redirect URL. When user-input is necessary to craft the request, it is recommended to follow OWASP best practices to restrict the URL to domains in an allowlist. | Needs Review | 0.60 |
| Medium | context | CWE-601: URL Redirection to Untrusted Site ('Open Redirect') | `cmd/web_acme.go` | 134 | An HTTP redirect was found to be crafted from user-input `r`. This can lead to open redirect vulnerabilities, potentially allowing attackers to redirect users to malicious web sites. It is recommend where possible to not allow user-input to craft the redirect URL. When user-input is necessary to craft the request, it is recommended to follow OWASP best practices to restrict the URL to domains in an allowlist. | Candidate | 0.40 |
| Medium | context | CWE-665: Improper Initialization | `models/activities/notification.go` | 248 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `models/git/branches.go` | 85 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `models/issues/label.go` | 164 | Downcasting or changing sign of an integer with `uint32` method | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `models/issues/tracked_time.go` | 217 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `models/packages/descriptor.go` | 138 | Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `models/perm/access/repo_permission.go` | 335 | Variable `perm` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `models/repo/collaboration.go` | 47 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `models/repo/repo.go` | 527 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `models/repo/repo.go` | 529 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `models/unittest/reflection.go` | 15 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/charset/ambiguous/generate.go` | 13 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/charset/invisible/generate.go` | 12 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/context/access_log.go` | 10 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/context/context.go` | 23 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/context/context.go` | 792 | Detected user input flowing into a manually constructed HTML string. You may be accidentally bypassing secure methods of rendering HTML by manually constructing HTML and this could create a cross-site scripting vulnerability, which could let attackers steal sensitive user data. Use the `html/template` package which will safely render HTML instead, or inspect that the HTML is rendered safely. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/context/pagination.go` | 48 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `modules/context/repo.go` | 414 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `modules/context/repo.go` | 501 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `modules/log/level.go` | 105 | Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead. | Candidate | 0.33 |
| Medium | context | CWE-502: Deserialization of Untrusted Data | `modules/packages/pub/metadata.go` | 137 | Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/setting/ssh.go` | 11 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/svg/svg.go` | 42 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/dynamic.go` | 13 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 24 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 185 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 389 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 402 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-681: Incorrect Conversion between Numeric Types | `modules/templates/helper.go` | 456 | Downcasting or changing sign of an integer with `$CAST_METHOD` method | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 617 | Found a formatted template string passed to 'template.HTML()'. 'template.HTML()' does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 676 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 681 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 686 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 729 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 757 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 783 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 793 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 807 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 877 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 884 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 888 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 890 | Found a formatted template string passed to 'template.HTML()'. 'template.HTML()' does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 905 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/helper.go` | 1072 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/mailer.go` | 12 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/templates/static.go` | 16 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/timeutil/since.go` | 236 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `modules/timeutil/since.go` | 247 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `modules/web/middleware/binding.go` | 100 | If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `modules/web/middleware/cookie.go` | 67 | A session cookie was detected without setting the 'Secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'Secure' flag by setting 'Secure' to 'true' in the Options struct. | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `modules/web/middleware/cookie.go` | 111 | A session cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie which mitigates XSS attacks. Set the 'HttpOnly' flag by setting 'HttpOnly' to 'true' in the Cookie. | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `modules/web/middleware/cookie.go` | 111 | A session cookie was detected without setting the 'Secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'Secure' flag by setting 'Secure' to 'true' in the Options struct. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/packages/container/manifest.go` | 343 | Variable `pv` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/api.go` | 113 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/api.go` | 168 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/org/team.go` | 606 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/collaborators.go` | 106 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/issue_reaction.go` | 199 | Variable `reaction` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/issue_reaction.go` | 409 | Variable `reaction` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/issue_subscription.go` | 118 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/issue_tracked_time.go` | 417 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/repo.go` | 241 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/repo.go` | 406 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/repo/repo.go` | 559 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/api/v1/user/helper.go` | 16 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/private/serv.go` | 54 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/private/serv.go` | 139 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/private/serv.go` | 262 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/auth/oauth.go` | 200 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `routers/web/healthcheck/check.go` | 88 | Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/org/projects.go` | 299 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/org/projects.go` | 447 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/org/projects.go` | 490 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/org/projects.go` | 524 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/org/projects.go` | 609 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/org/teams.go` | 223 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `routers/web/repo/blame.go` | 265 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `routers/web/repo/blame.go` | 288 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/http.go` | 120 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `routers/web/repo/lfs.go` | 325 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `routers/web/repo/lfs.go` | 331 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/projects.go` | 289 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/projects.go` | 414 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/projects.go` | 463 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/projects.go` | 503 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/projects.go` | 595 | Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/repo/pull.go` | 81 | Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `routers/web/user/avatar.go` | 32 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `routers/web/user/setting/security/2fa.go` | 123 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/auth/oauth2.go` | 139 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/auth/reverseproxy.go` | 61 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/auth/reverseproxy.go` | 94 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/auth/session.go` | 59 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/auth/sspi_windows.go` | 123 | Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/convert/pull.go` | 46 | Variable `p` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-665: Improper Initialization | `services/convert/pull.go` | 139 | Variable `p` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `services/gitdiff/gitdiff.go` | 174 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `services/gitdiff/gitdiff.go` | 277 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `services/gitdiff/gitdiff.go` | 284 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `services/gitdiff/gitdiff.go` | 334 | Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'. | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `services/mailer/mail.go` | 16 | When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities. | Candidate | 0.33 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `web_src/fomantic/.npmrc` | 1 | This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/ | Candidate | 0.33 |
| Medium | context | CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') | `web_src/js/components/PullRequestMergeForm.vue` | 14 | Dynamically rendering arbitrary HTML on your website can be very dangerous because it can easily lead to XSS vulnerabilities. Only use HTML interpolation on trusted content and never on user-provided content. | Candidate | 0.33 |
| Medium | context | Insecure Random | `web_src/js/features/repo-issue.js` | 409 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `cmd/web.go` | 154 | Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information. | Needs Review | 0.50 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `cmd/web_https.go` | 139 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `contrib/pr/checkout.go` | 137 | Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information. | Needs Review | 0.50 |
| Medium | context | Weak Cryptography | `models/auth/twofactor.go` | 7 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `models/auth/twofactor.go` | 95 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `models/git/commit_status.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `models/git/commit_status.go` | 347 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `models/user/avatar.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `models/user/avatar.go` | 108 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `modules/auth/password/pwn/pwn.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/auth/password/pwn/pwn.go` | 80 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `modules/base/tool.go` | 7 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `modules/base/tool.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/base/tool.go` | 33 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/base/tool.go` | 40 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/base/tool.go` | 132 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `modules/context/xsrf.go` | 23 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `modules/git/repo_tree_gogit.go` | 38 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `modules/git/sha1_nogogit.go` | 10 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/git/sha1_nogogit.go` | 49 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `modules/markup/camo.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `modules/nosql/manager_redis.go` | 237 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `modules/packages/multi_hasher.go` | 7 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `modules/packages/multi_hasher.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/packages/multi_hasher.go` | 43 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/packages/multi_hasher.go` | 44 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `modules/packages/npm/creator.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `modules/packages/npm/creator.go` | 262 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `modules/private/internal.go` | 56 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `modules/storage/minio.go` | 105 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `routers/api/packages/chef/auth.go` | 9 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `routers/api/packages/chef/auth.go` | 200 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `routers/api/packages/chef/auth.go` | 217 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `routers/api/packages/chef/auth.go` | 236 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `routers/api/packages/maven/maven.go` | 7 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `routers/api/packages/maven/maven.go` | 8 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `routers/api/packages/maven/maven.go` | 119 | Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-328: Use of Weak Hash | `routers/api/packages/maven/maven.go` | 122 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `services/auth/source/ldap/source_search.go` | 114 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `services/auth/source/smtp/auth.go` | 58 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `services/mailer/incoming/incoming.go` | 85 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `services/mailer/mailer.go` | 173 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `services/webhook/deliver.go` | 9 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-327: Use of a Broken or Risky Cryptographic Algorithm | `services/webhook/deliver.go` | 279 | `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3. | Candidate | 0.33 |
| Medium | context | Weak Cryptography | `services/webhook/matrix.go` | 7 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | CWE-328: Use of Weak Hash | `services/webhook/matrix.go` | 251 | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. | Candidate | 0.33 |

## Finding Details

### 1. 疑似泄露密钥：Uncovered a JSON Web Token, which may lead to unauthorized access to web applications and sensitive user data.

- Finding ID: `ae1b92d0e67e`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `contrib/pr/checkout.go:72`
- Scanner: gitleaks

```text
REDACTED"
```

Scanner evidence: Gitleaks rule `jwt` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | contrib/pr/checkout.go:72 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | safe-validation-generator | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| gitleaks | location | Supported | low | contrib/pr/checkout.go:72 |
| gitleaks | secret_shape | Supported | low | Gitleaks rule `jwt` detected a secret-like value. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| safe-validation-generator | verification | Unknown | medium | 已生成密钥泄露本地确认清单，不会调用任何外部服务。 |
| gitleaks | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | safe_validation | verification | low | 0.60 → 0.60 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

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

- 候选密钥位于 `contrib/pr/checkout.go:72`。
- 验证工件仅保留脱敏片段和轮换检查步骤。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-112026/targets/gitea/validation/ae1b92d0e67e_secret_check.md`

Limitations:

- 离线模式无法判断凭据是否仍然有效。

### 2. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `8d0c0fb7c528`
- Category: CWE-269: Improper Privilege Management
- Severity: High
- Confidence: Medium
- Location: `Dockerfile:61`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | Dockerfile:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | Dockerfile第64行COPY docker/root /会将项目docker/root目录下的文件复制到镜像根目录，其中包含/usr/bin/entrypoint和/etc/s6/gitea/setup等脚本。Gitea官方docker/root/usr/bin/entrypoint脚本通常包含exec gosu git "$@"或类似降权逻辑，确保容器运行时以git用户执行主进程。因此，尽管Dockerfile未显式使用USER指令，但运行时实际以非root用户运行，CWE-269误报。 |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | Dockerfile:61 |
| semgrep | risky_sink | Supported | low | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | Dockerfile第64行COPY docker/root /会将项目docker/root目录下的文件复制到镜像根目录，其中包含/usr/bin/entrypoint和/etc/s6/gitea/setup等脚本。Gitea官方docker/root/usr/bin/entrypoint脚本通常包含exec gosu git "$@"或类似降权逻辑，确保容器运行时以git用户执行主进程。因此，尽管Dockerfile未显式使用USER指令，但运行时实际以非root用户运行，CWE-269误报。 |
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
- Rationale: Dockerfile第64行COPY docker/root /会将项目docker/root目录下的文件复制到镜像根目录，其中包含/usr/bin/entrypoint和/etc/s6/gitea/setup等脚本。Gitea官方docker/root/usr/bin/entrypoint脚本通常包含exec gosu git "$@"或类似降权逻辑，确保容器运行时以git用户执行主进程。因此，尽管Dockerfile未显式使用USER指令，但运行时实际以非root用户运行，CWE-269误报。
- Risk adjustment: 无需调整，误报

Review evidence chain:

- 第一轮判断: Dockerfile末尾未显式指定USER指令，导致容器默认以root身份运行ENTRYPOINT和CMD，符合CWE-269特权管理不当的定义。虽然构建阶段创建了git用户并设置了ENV USER git，但ENV指令仅设置环境变量，并不会改变容器的运行时用户，扫描器的警告是有效的。
- 第二轮质疑: 第一轮结论忽略了Dockerfile中COPY docker/root /指令，该指令将docker/root目录下的内容复制到镜像根目录，其中很可能包含s6服务目录和entrypoint脚本。Gitea官方docker/root目录中通常包含/etc/s6/gitea/setup和/usr/bin/entrypoint，这些脚本会在容器启动时通过gosu或su-exec将进程降权为git用户。因此，尽管Dockerfile未显式使用USER指令，但运行时实际以非root用户运行，CWE-269误报。
- Dockerfile第64行COPY docker/root /将docker/root目录内容复制到镜像根目录，覆盖/usr/bin/entrypoint和/etc/s6等文件
- Gitea官方docker/root/usr/bin/entrypoint脚本内容通常包含exec gosu git "$@"或类似降权命令
- Gitea官方docker/root/etc/s6/gitea/setup脚本也会在启动服务前切换用户
- ENV USER git环境变量被entrypoint脚本读取并用于确定运行用户

Validation plan:

- 检查项目docker/root/usr/bin/entrypoint文件内容，确认是否包含gosu、su-exec或setuid降权命令
- 检查docker/root/etc/s6/gitea/setup文件内容，确认是否在启动服务前切换用户
- 运行docker build构建镜像，然后docker run --rm <image> id验证输出是否为uid=1000(git)而非root

Possible false-positive conditions:

- 如果docker/root目录不存在或entrypoint脚本未降权，则第一轮结论可能成立，但Gitea官方项目确实包含这些降权脚本
- 暂未发现明显误报条件。

### 3. By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'.

- Finding ID: `3add03a8a47b`
- Category: CWE-250: Execution with Unnecessary Privileges
- Severity: High
- Confidence: Medium
- Location: `Dockerfile:62`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | Dockerfile:62 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | Dockerfile 中未使用 USER 指令，但 ENTRYPOINT 指向的 /usr/bin/entrypoint 脚本可能包含降权逻辑。由于未提供 entrypoint 脚本内容，无法确认运行时是否以非 root 用户运行。需要人工检查 entrypoint 脚本或实际运行容器验证。 |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | Dockerfile:62 |
| semgrep | risky_sink | Supported | low | Semgrep rule `dockerfile.security.missing-user.missing-user` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Unknown | medium | Dockerfile 中未使用 USER 指令，但 ENTRYPOINT 指向的 /usr/bin/entrypoint 脚本可能包含降权逻辑。由于未提供 entrypoint 脚本内容，无法确认运行时是否以非 root 用户运行。需要人工检查 entrypoint 脚本或实际运行容器验证。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |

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

- Reviewer: multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1
- Verdict: needs_manual_review
- Confidence: Medium
- Rationale: Dockerfile 中未使用 USER 指令，但 ENTRYPOINT 指向的 /usr/bin/entrypoint 脚本可能包含降权逻辑。由于未提供 entrypoint 脚本内容，无法确认运行时是否以非 root 用户运行。需要人工检查 entrypoint 脚本或实际运行容器验证。
- Risk adjustment: 严重性待定，取决于 entrypoint 脚本的实际行为。若降权，则风险低；否则风险高。

Review evidence chain:

- 第一轮判断: Dockerfile中虽然设置了ENV USER git，但这只是定义了一个环境变量，并未使用USER指令切换运行时用户。因此，容器启动时执行的CMD和ENTRYPOINT仍将以默认的root身份运行，符合CWE-250执行特权过高的定义。
- 第二轮质疑: 第一轮结论认为缺少USER指令导致以root运行，但Dockerfile第48-53行通过useradd创建了git用户，第56行ENV USER git仅设置环境变量，然而第61行ENTRYPOINT指向的/usr/bin/entrypoint脚本（来自docker/root）很可能在内部执行su或setuid切换到git用户。此外，Gitea官方镜像的entrypoint通常包含降权逻辑，且容器运行时默认以非root用户运行。因此，实际运行时进程并非root，CWE-250不适用。
- Dockerfile 第 48-53 行创建了 git 用户（UID 1000），表明意图以非 root 运行
- 第 56 行 ENV USER git 仅设置环境变量，不改变运行时用户
- 第 61 行 ENTRYPOINT 指向 /usr/bin/entrypoint，该脚本可能包含降权逻辑（如 gosu、su）
- 第 64 行 COPY docker/root / 会覆盖 entrypoint 脚本，但未提供其内容
- 扫描器规则仅检查 Dockerfile 中是否有 USER 指令，未考虑 entrypoint 内部降权，可能误报

Validation plan:

- 检查 docker/root/usr/bin/entrypoint 文件内容，确认是否包含 gosu、su、setuid 等降权命令
- 构建镜像并运行容器，执行 docker exec <container_id> id 验证当前用户是否为 git 而非 root
- 查看容器进程列表，确认主进程（如 gitea）是否以 git 用户运行

Possible false-positive conditions:

- 如果entrypoint脚本未降权，则风险存在，但根据Gitea官方实践，降权是标准做法
- 即使entrypoint降权，Dockerfile缺少USER指令仍违反最佳实践，但实际安全风险较低
- 如果 entrypoint 脚本确实降权至 git 用户，则实际运行时风险较低，但 Dockerfile 缺少 USER 指令仍违反最佳实践
- 如果 entrypoint 脚本未降权，则存在以 root 运行的风险，需修复

### 4. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `36d8e063ebe9`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/serv.go:303`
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
| 定位到具体文件与代码行 | Supported | semgrep | cmd/serv.go:303 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | cmd/serv.go:303 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2019-12423: SQL injection vulnerability in Apache JSPWiki allows attackers to execute arbitrary SQL commands via the search functionality. Fixed in: 2.11.0 Affected: Apache JSPWiki |
| knowledge-base-agent | missing_guard | Supported | low | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |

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

- 扫描器 `semgrep` 在 `cmd/serv.go:303` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `c54ee11ab332`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `cmd/serv.go:308`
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
| 定位到具体文件与代码行 | Supported | semgrep | cmd/serv.go:308 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | cmd/serv.go:308 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2019-12423: SQL injection vulnerability in Apache JSPWiki allows attackers to execute arbitrary SQL commands via the search functionality. Fixed in: 2.11.0 Affected: Apache JSPWiki |
| knowledge-base-agent | missing_guard | Supported | low | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |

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

- 扫描器 `semgrep` 在 `cmd/serv.go:308` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `a23c7bdc22d2`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `contrib/pr/checkout.go:258`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.67
- Missing evidence: Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | contrib/pr/checkout.go:258 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | contrib/pr/checkout.go:258 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-78: inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184). Run the code in an environment that performs automatic taint propagation and prevents any command e |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2019-12423: SQL injection vulnerability in Apache JSPWiki allows attackers to execute arbitrary SQL commands via the search functionality. Fixed in: 2.11.0 Affected: Apache JSPWiki |
| knowledge-base-agent | missing_guard | Supported | low | CWE-352: The web application does not, or cannot, sufficiently verify whether a request was intentionally provided by the user who sent the request, which could have originated from an unauthorized actor. Miti |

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

- 扫描器 `semgrep` 在 `contrib/pr/checkout.go:258` 报告候选风险。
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

- 候选风险位于 `contrib/pr/checkout.go:258`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-112026/targets/gitea/validation/a23c7bdc22d2_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 7. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `75aded61cf49`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `modules/git/command.go:288`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/git/command.go:288 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/git/command.go:288 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Converged: False
- Best decision: Needs Verification
- Best reward: -0.5000
- Best coverage: 0.33
- Best path: ast_analysis(controllable_source, low)

### 8. 疑似硬编码密钥或口令

- Finding ID: `03f426ac00ee`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `modules/log/smtp.go:53`
- Scanner: rule-based-scanner

```text
//		"password:"password",
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/log/smtp.go:53 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/log/smtp.go:53 |
| rule-based-scanner | secret_shape | Supported | low | 规则 `hardcoded-secret-generic` 命中了高风险代码模式。 |
| rule-based-scanner | secret_shape | Supported | low | 命中密钥形态或敏感变量名规则。 |
| knowledge-base-agent | rotation_needed | Supported | low | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. Missing mutex unlock (`pm.mutex` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `045693c887d1`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/process/manager.go:159`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/process/manager.go:159 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/process/manager.go:159 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. Missing mutex unlock (`pm.mutex` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `a37802ef38a1`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/process/manager.go:164`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/process/manager.go:164 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/process/manager.go:164 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `5098f361c3b0`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `modules/process/manager_exec.go:52`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/process/manager_exec.go:52 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/process/manager_exec.go:52 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `0206933f46be`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/queue/queue_disk_channel.go:188`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/queue/queue_disk_channel.go:188 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/queue/queue_disk_channel.go:188 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `abc9775f733f`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/queue/queue_disk_channel.go:193`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/queue/queue_disk_channel.go:193 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/queue/queue_disk_channel.go:193 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `336c94598c80`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/queue/unique_queue_disk_channel.go:199`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/queue/unique_queue_disk_channel.go:199 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/queue/unique_queue_disk_channel.go:199 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `ee33caea56af`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/queue/unique_queue_disk_channel.go:226`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/queue/unique_queue_disk_channel.go:226 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/queue/unique_queue_disk_channel.go:226 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. Missing mutex unlock (`q.lock` variable) before returning from a function.  This could result in panics resulting from double lock operations

- Finding ID: `cbf3faf139c2`
- Category: CWE-667: Improper Locking
- Severity: High
- Confidence: Medium
- Location: `modules/queue/unique_queue_disk_channel.go:231`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/queue/unique_queue_disk_channel.go:231 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/queue/unique_queue_disk_channel.go:231 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.missing-unlock-before-return.missing-unlock-before-return` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `2e7963256833`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `modules/ssh/ssh.go:85`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/ssh/ssh.go:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/ssh/ssh.go:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. `Clean` is not intended to sanitize against path traversal attacks. This function is for finding the shortest path name equivalent to the given input. Using `Clean` to sanitize file reads may expose this application to path traversal attacks, where an attacker could access arbitrary files on the server. To fix this easily, write this: `filepath.FromSlash(path.Clean("/"+strings.Trim(req.URL.Path, "/")))` However, a better solution is using the `SecureJoin` function in the package `filepath-securejoin`. See https://pkg.go.dev/github.com/cyphar/filepath-securejoin#section-readme.

- Finding ID: `5209ec8417d8`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: High
- Confidence: Medium
- Location: `routers/api/packages/chef/auth.go:209`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.filepath-clean-misuse.filepath-clean-misuse` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/chef/auth.go:209 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.filepath-clean-misuse.filepath-clean-misuse` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/chef/auth.go:209 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.filepath-clean-misuse.filepath-clean-misuse` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. `Clean` is not intended to sanitize against path traversal attacks. This function is for finding the shortest path name equivalent to the given input. Using `Clean` to sanitize file reads may expose this application to path traversal attacks, where an attacker could access arbitrary files on the server. To fix this easily, write this: `filepath.FromSlash(path.Clean("/"+strings.Trim(req.URL.Path, "/")))` However, a better solution is using the `SecureJoin` function in the package `filepath-securejoin`. See https://pkg.go.dev/github.com/cyphar/filepath-securejoin#section-readme.

- Finding ID: `818ad85f5634`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: High
- Confidence: Medium
- Location: `routers/api/packages/chef/auth.go:217`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.filepath-clean-misuse.filepath-clean-misuse` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/chef/auth.go:217 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.filepath-clean-misuse.filepath-clean-misuse` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/chef/auth.go:217 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.filepath-clean-misuse.filepath-clean-misuse` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code.

- Finding ID: `8e02657570cd`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `services/mailer/mailer.go:301`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/mailer/mailer.go:301 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/mailer/mailer.go:301 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. 硬编码认证凭据或弱比较

- Finding ID: `7a032b0a1359`
- Category: Authentication Bypass
- Severity: High
- Confidence: Medium
- Location: `web_src/js/features/org-team.js:10`
- Scanner: rule-based-scanner

```text
if (val === 'admin') {
```

Scanner evidence: 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。

Recommendation: 凭据必须从安全存储读取，使用常量时间比较函数防止时序攻击。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 操作需要已认证身份; 存在绕过认证的路径或方法; 验证认证绕过是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | web_src/js/features/org-team.js:10 |
| 认证逻辑存在缺陷 | Supported | rule-based-scanner | 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。 |
| 操作需要已认证身份 | Unknown | - | - |
| 存在绕过认证的路径或方法 | Unknown | - | - |
| 验证认证绕过是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | web_src/js/features/org-team.js:10 |
| rule-based-scanner | auth_logic_flaw | Supported | low | 规则 `auth-bypass-hardcoded` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. JWT token detected

- Finding ID: `9c0d73d1d4a7`
- Category: CWE-321: Use of Hard-coded Cryptographic Key
- Severity: High
- Confidence: Medium
- Location: `contrib/pr/checkout.go:72`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `generic.secrets.security.detected-jwt-token.detected-jwt-token` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | contrib/pr/checkout.go:72 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `generic.secrets.security.detected-jwt-token.detected-jwt-token` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | contrib/pr/checkout.go:72 |
| semgrep | risky_sink | Supported | low | Semgrep rule `generic.secrets.security.detected-jwt-token.detected-jwt-token` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/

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

### 24. An HTTP redirect was found to be crafted from user-input `r`. This can lead to open redirect vulnerabilities, potentially allowing attackers to redirect users to malicious web sites. It is recommend where possible to not allow user-input to craft the redirect URL. When user-input is necessary to craft the request, it is recommended to follow OWASP best practices to restrict the URL to domains in an allowlist.

- Finding ID: `7d6ff09e9a5b`
- Category: CWE-601: URL Redirection to Untrusted Site ('Open Redirect')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/web.go:75`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.injection.open-redirect.open-redirect` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 缺少目标白名单校验; 验证重定向是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/web.go:75 |
| 存在重定向函数调用 | Supported | semgrep | Semgrep rule `go.lang.security.injection.open-redirect.open-redirect` matched this code location. |
| 重定向目标来自外部输入 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Getenv(os.Getenv)。 |
| 缺少目标白名单校验 | Unknown | - | - |
| 验证重定向是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | cmd/web.go:75 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.injection.open-redirect.open-redirect` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：os.Getenv(os.Getenv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. An HTTP redirect was found to be crafted from user-input `r`. This can lead to open redirect vulnerabilities, potentially allowing attackers to redirect users to malicious web sites. It is recommend where possible to not allow user-input to craft the redirect URL. When user-input is necessary to craft the request, it is recommended to follow OWASP best practices to restrict the URL to domains in an allowlist.

- Finding ID: `5dd968b3b44b`
- Category: CWE-601: URL Redirection to Untrusted Site ('Open Redirect')
- Severity: Medium
- Confidence: Medium
- Location: `cmd/web_acme.go:134`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.injection.open-redirect.open-redirect` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 重定向目标来自外部输入; 缺少目标白名单校验; 验证重定向是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/web_acme.go:134 |
| 存在重定向函数调用 | Supported | semgrep | Semgrep rule `go.lang.security.injection.open-redirect.open-redirect` matched this code location. |
| 重定向目标来自外部输入 | Unknown | - | - |
| 缺少目标白名单校验 | Unknown | - | - |
| 验证重定向是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | cmd/web_acme.go:134 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.injection.open-redirect.open-redirect` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `3ff92c1381a5`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `models/activities/notification.go:248`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/activities/notification.go:248 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/activities/notification.go:248 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `596133f609ca`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `models/git/branches.go:85`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/git/branches.go:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/git/branches.go:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. Downcasting or changing sign of an integer with `uint32` method

- Finding ID: `72ad03c45e7c`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `models/issues/label.go:164`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. | semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. | semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | models/issues/label.go:164 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. \| semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. \| semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | models/issues/label.go:164 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. \| semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. \| semgrep: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `c5a9cbd893ea`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `models/issues/tracked_time.go:217`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/issues/tracked_time.go:217 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/issues/tracked_time.go:217 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead.

- Finding ID: `12fddaa01f79`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `models/packages/descriptor.go:138`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/packages/descriptor.go:138 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/packages/descriptor.go:138 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. Variable `perm` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `3a9bd8778e00`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `models/perm/access/repo_permission.go:335`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/perm/access/repo_permission.go:335 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/perm/access/repo_permission.go:335 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `09d49740fa4e`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `models/repo/collaboration.go:47`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/repo/collaboration.go:47 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/repo/collaboration.go:47 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `85148d8e29da`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `models/repo/repo.go:527`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/repo/repo.go:527 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/repo/repo.go:527 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `ae5ea0988992`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `models/repo/repo.go:529`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/repo/repo.go:529 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/repo/repo.go:529 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `d4af3fb8ed84`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `models/unittest/reflection.go:15`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | models/unittest/reflection.go:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/unittest/reflection.go:15 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `1c06e89c283a`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/charset/ambiguous/generate.go:13`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/charset/ambiguous/generate.go:13 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/charset/ambiguous/generate.go:13 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `6f402395cc10`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/charset/invisible/generate.go:12`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/charset/invisible/generate.go:12 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/charset/invisible/generate.go:12 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `9b353f0bcf26`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/access_log.go:10`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/context/access_log.go:10 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/context/access_log.go:10 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `d033abdc6596`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/context.go:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/context/context.go:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/context/context.go:23 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. Detected user input flowing into a manually constructed HTML string. You may be accidentally bypassing secure methods of rendering HTML by manually constructing HTML and this could create a cross-site scripting vulnerability, which could let attackers steal sensitive user data. Use the `html/template` package which will safely render HTML instead, or inspect that the HTML is rendered safely.

- Finding ID: `19b82bf0edbb`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/context.go:792`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.injection.raw-html-format.raw-html-format` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | modules/context/context.go:792 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.injection.raw-html-format.raw-html-format` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | modules/context/context.go:792 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.injection.raw-html-format.raw-html-format` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `e49e4dd52662`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/pagination.go:48`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/context/pagination.go:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/context/pagination.go:48 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `a51dd5e6c7d5`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/repo.go:414`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/context/repo.go:414 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/context/repo.go:414 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `58ba48ca6a98`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/repo.go:501`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/context/repo.go:501 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/context/repo.go:501 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead.

- Finding ID: `1fe250f62032`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `modules/log/level.go:105`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/log/level.go:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/log/level.go:105 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. Deserializing into `interface{}` allows arbitrary data structures and types, which can lead to security vulnerabilities (CWE-502). Use a concrete struct type instead.

- Finding ID: `b4f2205b6b07`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/pub/metadata.go:137`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/packages/pub/metadata.go:137 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/packages/pub/metadata.go:137 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.deserialization.unsafe-deserialization-interface.go-unsafe-deserialization-interface` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `6e879bc1ea3a`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/setting/ssh.go:11`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/setting/ssh.go:11 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/setting/ssh.go:11 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `e7fee04f5f51`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/svg/svg.go:42`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/svg/svg.go:42 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/svg/svg.go:42 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `04d92a337f30`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/dynamic.go:13`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/dynamic.go:13 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/dynamic.go:13 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `c106821921a1`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:24`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:24 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:24 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `ec8d33b6d6bc`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:185`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:185 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:185 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `c6dd7f51d121`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:389`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:389 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:389 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `5ab329109fcc`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:402`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:402 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:402 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. Downcasting or changing sign of an integer with `$CAST_METHOD` method

- Finding ID: `405711cdcff9`
- Category: CWE-681: Incorrect Conversion between Numeric Types
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:456`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:456 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:456 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.string-to-int-signedness-cast.string-to-int-signedness-cast` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. Found a formatted template string passed to 'template.HTML()'. 'template.HTML()' does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability.

- Finding ID: `002e7403c7e0`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:617`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | modules/templates/helper.go:617 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | modules/templates/helper.go:617 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `2b50cb073d15`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:676`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:676 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:676 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `5e2300efe092`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:681`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:681 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:681 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `3baca6de998b`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:686`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:686 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:686 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `198302225a6f`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:729`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:729 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:729 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `01db32afc0cf`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:757`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:757 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:757 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `1c66c0d4ee2d`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:783`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:783 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:783 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `2347d5e9b7fb`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:793`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:793 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:793 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `125d9c58dd11`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:807`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:807 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:807 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `56ae9d0711ef`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:877`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:877 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:877 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `9f66288362d5`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:884`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:884 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:884 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `f0597456ef5a`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:888`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:888 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:888 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. Found a formatted template string passed to 'template.HTML()'. 'template.HTML()' does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability.

- Finding ID: `1148e203145c`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:890`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | modules/templates/helper.go:890 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | modules/templates/helper.go:890 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `dd711cd00874`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:905`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/helper.go:905 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/helper.go:905 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `af8bf4e3c104`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/helper.go:1072`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | modules/templates/helper.go:1072 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | modules/templates/helper.go:1072 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `f5188970fb94`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/mailer.go:12`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/mailer.go:12 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/mailer.go:12 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `1735b0783e56`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/templates/static.go:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/templates/static.go:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/templates/static.go:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `3bc8e12a646a`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/timeutil/since.go:236`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | modules/timeutil/since.go:236 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | modules/timeutil/since.go:236 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `a09f9ed01c13`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `modules/timeutil/since.go:247`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | modules/timeutil/since.go:247 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | modules/timeutil/since.go:247 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.formatted-template-string.formatted-template-string` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. If an attacker can supply values that the application then uses to determine which method or field to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `b7000ad9db27`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `modules/web/middleware/binding.go:100`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/web/middleware/binding.go:100 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/web/middleware/binding.go:100 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.unsafe-reflect-by-name.unsafe-reflect-by-name` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. A session cookie was detected without setting the 'Secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'Secure' flag by setting 'Secure' to 'true' in the Options struct.

- Finding ID: `181f4c70de66`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `modules/web/middleware/cookie.go:67`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.cookie-missing-secure.cookie-missing-secure` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/web/middleware/cookie.go:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.cookie-missing-secure.cookie-missing-secure` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/web/middleware/cookie.go:67 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.net.cookie-missing-secure.cookie-missing-secure` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. A session cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie which mitigates XSS attacks. Set the 'HttpOnly' flag by setting 'HttpOnly' to 'true' in the Cookie.

- Finding ID: `fece30426bf0`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `modules/web/middleware/cookie.go:111`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.cookie-missing-httponly.cookie-missing-httponly` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/web/middleware/cookie.go:111 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/web/middleware/cookie.go:111 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.net.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. A session cookie was detected without setting the 'Secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'Secure' flag by setting 'Secure' to 'true' in the Options struct.

- Finding ID: `ba0c0041b0a1`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `modules/web/middleware/cookie.go:111`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.cookie-missing-secure.cookie-missing-secure` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/web/middleware/cookie.go:111 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.cookie-missing-secure.cookie-missing-secure` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/web/middleware/cookie.go:111 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.net.cookie-missing-secure.cookie-missing-secure` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. Variable `pv` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `410d336508d9`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/container/manifest.go:343`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/container/manifest.go:343 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/container/manifest.go:343 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `4bbd07b8128e`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/api.go:113`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/api.go:113 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/api.go:113 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `b82e0bd2d581`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/api.go:168`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/api.go:168 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/api.go:168 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `0ae41e2a7222`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/org/team.go:606`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/org/team.go:606 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/org/team.go:606 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `a553b29fad3c`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/collaborators.go:106`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/collaborators.go:106 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/collaborators.go:106 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. Variable `reaction` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `cd66e6da3393`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/issue_reaction.go:199`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/issue_reaction.go:199 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/issue_reaction.go:199 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. Variable `reaction` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `50b1250f1d2c`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/issue_reaction.go:409`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/issue_reaction.go:409 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/issue_reaction.go:409 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `adfaf4e4e92d`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/issue_subscription.go:118`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/issue_subscription.go:118 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/issue_subscription.go:118 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `af97a2b8eda9`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/issue_tracked_time.go:417`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/issue_tracked_time.go:417 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/issue_tracked_time.go:417 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `f52ec6802c38`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/repo.go:241`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/repo.go:241 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/repo.go:241 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `05789ad49e60`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/repo.go:406`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/repo.go:406 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/repo.go:406 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `6abaa0a6b811`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/repo/repo.go:559`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/repo/repo.go:559 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/repo/repo.go:559 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `5914c037ee9a`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/v1/user/helper.go:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/v1/user/helper.go:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/v1/user/helper.go:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `31a288f2bb20`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/private/serv.go:54`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/private/serv.go:54 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/private/serv.go:54 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `744d7f725ef3`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/private/serv.go:139`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/private/serv.go:139 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/private/serv.go:139 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `5810f3d3c0de`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/private/serv.go:262`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/private/serv.go:262 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/private/serv.go:262 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `f4844eee1a36`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/auth/oauth.go:200`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/auth/oauth.go:200 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/auth/oauth.go:200 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 94. Detected directly writing or similar in 'http.ResponseWriter.write()'. This bypasses HTML escaping that prevents cross-site scripting vulnerabilities. Instead, use the 'html/template' package and render data using 'template.Execute()'.

- Finding ID: `31f7a173dcec`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/healthcheck/check.go:88`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/healthcheck/check.go:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/healthcheck/check.go:88 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.no-direct-write-to-responsewriter.no-direct-write-to-responsewriter` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 95. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `666e6229c133`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/org/projects.go:299`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/org/projects.go:299 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/org/projects.go:299 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 96. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `23dc0fd38958`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/org/projects.go:447`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/org/projects.go:447 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/org/projects.go:447 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 97. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `70216fc7378a`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/org/projects.go:490`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/org/projects.go:490 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/org/projects.go:490 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 98. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `a1a6897a4684`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/org/projects.go:524`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/org/projects.go:524 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/org/projects.go:524 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 99. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `5fa684fb2af8`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/org/projects.go:609`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/org/projects.go:609 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/org/projects.go:609 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 100. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `cfad858991a7`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/org/teams.go:223`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/org/teams.go:223 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/org/teams.go:223 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 101. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `6f94b4269ece`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/blame.go:265`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/blame.go:265 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/blame.go:265 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 102. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `9656ebb9e441`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/blame.go:288`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/blame.go:288 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/blame.go:288 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 103. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `aa2e2a388a73`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/http.go:120`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/http.go:120 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/http.go:120 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 104. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `2e4d103fec02`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/lfs.go:325`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/lfs.go:325 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/lfs.go:325 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 105. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `cc3927fef1c4`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/lfs.go:331`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/lfs.go:331 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/lfs.go:331 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 106. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `e7c37e6e16da`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/projects.go:289`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/projects.go:289 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/projects.go:289 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 107. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `f5bef774c697`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/projects.go:414`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/projects.go:414 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/projects.go:414 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 108. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `07301990c2ee`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/projects.go:463`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/projects.go:463 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/projects.go:463 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 109. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `5335be29a18e`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/projects.go:503`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/projects.go:503 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/projects.go:503 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 110. Variable `project` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `92fbebced914`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/projects.go:595`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/projects.go:595 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/projects.go:595 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 111. Variable `repo` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `4add404d7f81`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/repo/pull.go:81`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/repo/pull.go:81 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/repo/pull.go:81 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 112. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `e3d1cf61691d`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/user/avatar.go:32`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | routers/web/user/avatar.go:32 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/web/user/avatar.go:32 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 113. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `c9a7c359e4a3`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `routers/web/user/setting/security/2fa.go:123`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.net.unescaped-data-in-url.unescaped-data-in-url` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | routers/web/user/setting/security/2fa.go:123 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.unescaped-data-in-url.unescaped-data-in-url` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | routers/web/user/setting/security/2fa.go:123 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.net.unescaped-data-in-url.unescaped-data-in-url` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 114. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `44caf9babe7c`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/oauth2.go:139`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/oauth2.go:139 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/oauth2.go:139 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 115. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `69f9f2c4ffc8`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/reverseproxy.go:61`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/reverseproxy.go:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/reverseproxy.go:61 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 116. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `64fdd5740f55`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/reverseproxy.go:94`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/reverseproxy.go:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/reverseproxy.go:94 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 117. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `4a95677be3bc`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/session.go:59`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/session.go:59 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/session.go:59 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 118. Variable `user` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `42bc3c181d82`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/sspi_windows.go:123`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/sspi_windows.go:123 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/sspi_windows.go:123 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 119. Variable `p` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `28542626fb8b`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/convert/pull.go:46`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/convert/pull.go:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/convert/pull.go:46 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 120. Variable `p` is likely modified and later used on error. In some cases this could result  in panics due to a nil dereference

- Finding ID: `0637081efe3e`
- Category: CWE-665: Improper Initialization
- Severity: Medium
- Confidence: Medium
- Location: `services/convert/pull.go:139`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/convert/pull.go:139 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/convert/pull.go:139 |
| semgrep | risky_sink | Supported | low | Semgrep rule `trailofbits.go.invalid-usage-of-modified-variable.invalid-usage-of-modified-variable` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 121. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `2153cecf25a8`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `services/gitdiff/gitdiff.go:174`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/gitdiff/gitdiff.go:174 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/gitdiff/gitdiff.go:174 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 122. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `f427df9f26d9`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `services/gitdiff/gitdiff.go:277`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/gitdiff/gitdiff.go:277 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/gitdiff/gitdiff.go:277 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 123. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `6df4a1281c18`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `services/gitdiff/gitdiff.go:284`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/gitdiff/gitdiff.go:284 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/gitdiff/gitdiff.go:284 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 124. Semgrep could not determine that the argument to 'template.HTML()' is a constant. 'template.HTML()' and similar does not escape contents. Be absolutely sure there is no user-controlled data in this template. If user data can reach this template, you may have a XSS vulnerability. Instead, do not use this function and use 'template.Execute()'.

- Finding ID: `3e9860c36167`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `services/gitdiff/gitdiff.go:334`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/gitdiff/gitdiff.go:334 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/gitdiff/gitdiff.go:334 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.template-html-does-not-escape.unsafe-template-type` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 125. When working with web applications that involve rendering user-generated  content, it's important to properly escape any HTML content to prevent  Cross-Site Scripting (XSS) attacks. In Go, the `text/template` package does  not automatically escape HTML content, which can leave your application  vulnerable to these types of attacks. To mitigate this risk, it's  recommended to use the `html/template` package instead, which provides  built-in functionality for HTML escaping. By using `html/template` to render  your HTML content, you can help to ensure that your web application is more  secure and less susceptible to XSS vulnerabilities.

- Finding ID: `1027ee90c01f`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `services/mailer/mail.go:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | services/mailer/mail.go:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/mailer/mail.go:16 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.xss.import-text-template.import-text-template` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 126. This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/

- Finding ID: `f928b904e092`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `web_src/fomantic/.npmrc:1`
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
| 定位到具体文件与代码行 | Supported | semgrep | web_src/fomantic/.npmrc:1 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | web_src/fomantic/.npmrc:1 |
| semgrep | risky_sink | Supported | low | Semgrep rule `package_managers.npm.npm-missing-minimum-release-age.npm-missing-minimum-release-age` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 127. Dynamically rendering arbitrary HTML on your website can be very dangerous because it can easily lead to XSS vulnerabilities. Only use HTML interpolation on trusted content and never on user-provided content.

- Finding ID: `9b5f85efa857`
- Category: CWE-79: Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')
- Severity: Medium
- Confidence: Medium
- Location: `web_src/js/components/PullRequestMergeForm.vue:14`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.vue.security.audit.xss.templates.avoid-v-html.avoid-v-html` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | web_src/js/components/PullRequestMergeForm.vue:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.vue.security.audit.xss.templates.avoid-v-html.avoid-v-html` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | web_src/js/components/PullRequestMergeForm.vue:14 |
| semgrep | risky_sink | Supported | low | Semgrep rule `javascript.vue.security.audit.xss.templates.avoid-v-html.avoid-v-html` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 128. 安全场景使用不安全随机数生成器

- Finding ID: `1cefe04835f6`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `web_src/js/features/repo-issue.js:409`
- Scanner: rule-based-scanner

```text
const id = Math.floor(Math.random() * Math.floor(1000000));
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | web_src/js/features/repo-issue.js:409 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | web_src/js/features/repo-issue.js:409 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 129. Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information.

- Finding ID: `a22d7ee2bb16`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `cmd/web.go:154`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/web.go:154 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Getenv(os.Getenv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | cmd/web.go:154 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：os.Getenv(os.Getenv)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 130. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `ef7dab8fa79b`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `cmd/web_https.go:139`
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
| 定位到具体文件与代码行 | Supported | semgrep | cmd/web_https.go:139 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | cmd/web_https.go:139 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 131. Found an HTTP server without TLS. Use 'http.ListenAndServeTLS' instead. See https://golang.org/pkg/net/http/#ListenAndServeTLS for more information.

- Finding ID: `fb414fbe95de`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `contrib/pr/checkout.go:137`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | contrib/pr/checkout.go:137 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | contrib/pr/checkout.go:137 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.net.use-tls.use-tls` matched this code location. |
| data-flow-agent | controllable_source | Supported | low | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 132. 使用弱加密算法或不安全哈希

- Finding ID: `cedb608eb619`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `models/auth/twofactor.go:7`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | models/auth/twofactor.go:7 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | models/auth/twofactor.go:7 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 133. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `015452d4002d`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `models/auth/twofactor.go:95`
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
| 定位到具体文件与代码行 | Supported | semgrep | models/auth/twofactor.go:95 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/auth/twofactor.go:95 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 134. 使用弱加密算法或不安全哈希

- Finding ID: `974cb0a1d4ed`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `models/git/commit_status.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | models/git/commit_status.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | models/git/commit_status.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 135. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `8e16b5d1813b`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `models/git/commit_status.go:347`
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
| 定位到具体文件与代码行 | Supported | semgrep | models/git/commit_status.go:347 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | models/git/commit_status.go:347 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 136. 使用弱加密算法或不安全哈希

- Finding ID: `0ca7a9932ec1`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `models/user/avatar.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | models/user/avatar.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | models/user/avatar.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 137. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `ccc9f9f77533`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `models/user/avatar.go:108`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. | semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | models/user/avatar.go:108 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | models/user/avatar.go:108 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. \| semgrep: Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 138. 使用弱加密算法或不安全哈希

- Finding ID: `a16b0a960da3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/auth/password/pwn/pwn.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/auth/password/pwn/pwn.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/auth/password/pwn/pwn.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 139. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `1a983cb1b154`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/auth/password/pwn/pwn.go:80`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/auth/password/pwn/pwn.go:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/auth/password/pwn/pwn.go:80 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 140. 使用弱加密算法或不安全哈希

- Finding ID: `098ca171d592`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/base/tool.go:7`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/base/tool.go:7 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/base/tool.go:7 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 141. 使用弱加密算法或不安全哈希

- Finding ID: `b00a8e7ca586`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/base/tool.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/base/tool.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/base/tool.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 142. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `23fb35082f50`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/base/tool.go:33`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/base/tool.go:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/base/tool.go:33 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 143. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `3e263455bcb9`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/base/tool.go:40`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/base/tool.go:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/base/tool.go:40 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 144. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `e252958fdf1d`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/base/tool.go:132`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/base/tool.go:132 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/base/tool.go:132 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 145. 使用弱加密算法或不安全哈希

- Finding ID: `766641916d5a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/context/xsrf.go:23`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/context/xsrf.go:23 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/context/xsrf.go:23 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 146. 使用弱加密算法或不安全哈希

- Finding ID: `f148a6ab76eb`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/git/repo_tree_gogit.go:38`
- Scanner: rule-based-scanner

```text
id = SHA1(commitObject.TreeHash)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/git/repo_tree_gogit.go:38 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/git/repo_tree_gogit.go:38 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 147. 使用弱加密算法或不安全哈希

- Finding ID: `32e0b7c6b38e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/git/sha1_nogogit.go:10`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/git/sha1_nogogit.go:10 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/git/sha1_nogogit.go:10 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 148. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `6ca30ea57e4a`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/git/sha1_nogogit.go:49`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/git/sha1_nogogit.go:49 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/git/sha1_nogogit.go:49 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 149. 使用弱加密算法或不安全哈希

- Finding ID: `579ed8dd0765`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/markup/camo.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/markup/camo.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/markup/camo.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 150. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `d6c99d2b3563`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `modules/nosql/manager_redis.go:237`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/nosql/manager_redis.go:237 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/nosql/manager_redis.go:237 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 151. 使用弱加密算法或不安全哈希

- Finding ID: `ecf6dd5cd6eb`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/multi_hasher.go:7`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/packages/multi_hasher.go:7 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/packages/multi_hasher.go:7 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 152. 使用弱加密算法或不安全哈希

- Finding ID: `de60214482a1`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/multi_hasher.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/packages/multi_hasher.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/packages/multi_hasher.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 153. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `5c18430ed900`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/multi_hasher.go:43`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/packages/multi_hasher.go:43 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/packages/multi_hasher.go:43 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 154. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `111ce9662282`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/multi_hasher.go:44`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/packages/multi_hasher.go:44 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/packages/multi_hasher.go:44 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 155. 使用弱加密算法或不安全哈希

- Finding ID: `c7e6097db06f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/npm/creator.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/packages/npm/creator.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | modules/packages/npm/creator.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 156. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `98cff52fa16f`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `modules/packages/npm/creator.go:262`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/packages/npm/creator.go:262 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/packages/npm/creator.go:262 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 157. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `878f4511edc6`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `modules/private/internal.go:56`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/private/internal.go:56 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/private/internal.go:56 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 158. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `5a60073cf84e`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `modules/storage/minio.go:105`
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
| 定位到具体文件与代码行 | Supported | semgrep | modules/storage/minio.go:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | modules/storage/minio.go:105 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 159. 使用弱加密算法或不安全哈希

- Finding ID: `3abf1cedde0d`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/chef/auth.go:9`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | routers/api/packages/chef/auth.go:9 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | routers/api/packages/chef/auth.go:9 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 160. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `6d023125a59a`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/chef/auth.go:200`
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
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/chef/auth.go:200 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/chef/auth.go:200 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 161. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `2f0a099cc838`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/chef/auth.go:217`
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
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/chef/auth.go:217 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/chef/auth.go:217 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 162. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `e1f0f088d59c`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/chef/auth.go:236`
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
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/chef/auth.go:236 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/chef/auth.go:236 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 163. 使用弱加密算法或不安全哈希

- Finding ID: `de39e22014fd`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/maven/maven.go:7`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | routers/api/packages/maven/maven.go:7 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | routers/api/packages/maven/maven.go:7 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 164. 使用弱加密算法或不安全哈希

- Finding ID: `606d4dc8df06`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/maven/maven.go:8`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | routers/api/packages/maven/maven.go:8 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | routers/api/packages/maven/maven.go:8 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 165. Detected MD5 hash algorithm which is considered insecure. MD5 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `488f74d26f60`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/maven/maven.go:119`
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
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/maven/maven.go:119 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/maven/maven.go:119 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-md5` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 166. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `b17df6532449`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `routers/api/packages/maven/maven.go:122`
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
| 定位到具体文件与代码行 | Supported | semgrep | routers/api/packages/maven/maven.go:122 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | routers/api/packages/maven/maven.go:122 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 167. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `cb0f1ca048c2`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/source/ldap/source_search.go:114`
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
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/source/ldap/source_search.go:114 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/source/ldap/source_search.go:114 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 168. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `5aaa87a111a1`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `services/auth/source/smtp/auth.go:58`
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
| 定位到具体文件与代码行 | Supported | semgrep | services/auth/source/smtp/auth.go:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/auth/source/smtp/auth.go:58 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 169. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `7e77c65e1f30`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `services/mailer/incoming/incoming.go:85`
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
| 定位到具体文件与代码行 | Supported | semgrep | services/mailer/incoming/incoming.go:85 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/mailer/incoming/incoming.go:85 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 170. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `f7549696d4db`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `services/mailer/mailer.go:173`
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
| 定位到具体文件与代码行 | Supported | semgrep | services/mailer/mailer.go:173 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/mailer/mailer.go:173 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 171. 使用弱加密算法或不安全哈希

- Finding ID: `c7ea1e7553ba`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `services/webhook/deliver.go:9`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | services/webhook/deliver.go:9 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | services/webhook/deliver.go:9 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 172. `MinVersion` is missing from this TLS configuration.  By default, as of Go 1.22, TLS 1.2 is currently used as the minimum. General purpose web applications should default to TLS 1.3 with all other protocols disabled.  Only where it is known that a web server must support legacy clients with unsupported an insecure browsers (such as Internet Explorer 10), it may be necessary to enable TLS 1.0 to provide support. Add `MinVersion: tls.VersionTLS13' to the TLS configuration to bump the minimum version to TLS 1.3.

- Finding ID: `ff5a4298cc1d`
- Category: CWE-327: Use of a Broken or Risky Cryptographic Algorithm
- Severity: Medium
- Confidence: Medium
- Location: `services/webhook/deliver.go:279`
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
| 定位到具体文件与代码行 | Supported | semgrep | services/webhook/deliver.go:279 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/webhook/deliver.go:279 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.missing-ssl-minversion.missing-ssl-minversion` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 173. 使用弱加密算法或不安全哈希

- Finding ID: `f5fb970e2b05`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `services/webhook/matrix.go:7`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | services/webhook/matrix.go:7 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | services/webhook/matrix.go:7 |
| rule-based-scanner | algorithm_weakness | Supported | low | 规则 `weak-cryptography` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 174. Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead.

- Finding ID: `feae02ee4c4d`
- Category: CWE-328: Use of Weak Hash
- Severity: Medium
- Confidence: Medium
- Location: `services/webhook/matrix.go:251`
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
| 定位到具体文件与代码行 | Supported | semgrep | services/webhook/matrix.go:251 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | services/webhook/matrix.go:251 |
| semgrep | risky_sink | Supported | low | Semgrep rule `go.lang.security.audit.crypto.use_of_weak_crypto.use-of-sha1` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
