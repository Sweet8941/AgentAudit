# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\spring-framework-main`
- Source files: 7534
- Languages: Java(7434), JavaScript(13), Python(2), Ruby(2), SQL(73), Shell(10)
- Frameworks: Spring
- Dependency files: build.gradle, buildSrc/build.gradle
- Entry points: 13
- Symbols indexed: 500
- Data-flow facts: 4

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 93
- Critical / High: 11
- Priority triage: 4
- Verified / Confirmed: 0
- Rejected: 2
- Filtering statistics: `{"raw": 146, "after_filter": 98, "after_dedup": 93, "security": 93, "quality": 0, "priority": 4, "review": 7, "context": 82}`
- LLM budget record: `{"total_calls": 18, "total_cost_cny": 0.0785, "total_input_tokens": 29320, "total_output_tokens": 7866, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 6, "input_tokens": 4099, "output_tokens": 2478, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 6, "input_tokens": 9118, "output_tokens": 2785, "cost_cny": 0.0146}, "deepseek-v4-pro": {"calls": 6, "input_tokens": 16103, "output_tokens": 2603, "cost_cny": 0.0639}}, "by_role": {"xfyun:auditor": {"calls": 6, "input_tokens": 4099, "output_tokens": 2478, "cost_cny": 0.0}, "deepseek:critic": {"calls": 6, "input_tokens": 9118, "output_tokens": 2785, "cost_cny": 0.0146}, "deepseek:judge": {"calls": 6, "input_tokens": 16103, "output_tokens": 2603, "cost_cny": 0.0639}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 3

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | skipped | 未检索到该项目的审计历史记忆。 |
| recon-agent | repository_analysis | completed | 识别 7534 个源码文件、2 个依赖文件、13 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / Spring; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 93 个候选风险。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | 217b7c969daf: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=needs_manual_review/Medium |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| llm-auditor-agent | llm_review | completed | target=propagation; cost=medium; review=needs_manual_review/Medium |
| evidence-planner | iterative_verification | completed | 467472e7eab8: 3 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | bf1b5ee52451: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 3c65f1e51345: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | e268525469ce: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 32c4ca8d7792: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| evidence-planner | iterative_verification | completed | ee0e7100a30d: 1 轮迭代，覆盖率 0.33，裁决 Needs Verification。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，370146dd24fc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8172eb1ac497 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f81cd41e0e79 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4574c25c3107 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，75a26ae38ab2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6b4724e52ffb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，058b97841060 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1f252f3d4ecc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c37bc38affa1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3f9e5c00e87 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e1da13193f7a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7c42dabcae60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c7824ed264e8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c0231ee6cb05 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e53f27a121c2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b876502a6dab 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1253f88be617 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，28110bdcb5a6 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1db8d2c3c968 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，9da4ed11e93d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，153f3094a2bf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，57c5e6d1548a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，7a1bd1d8645a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a898222f0d28 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bf4e3214eebf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2860148fd36e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c91d1f57c736 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，93ab4fb0ea07 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cc5b8e631320 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2f3c10a40b13 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0280a88eca0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2ee5c3087cd7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，950fdf4f365c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4213a86c507a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，19c350928ccb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f22e192e2f74 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6ce3017f2207 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，517c6de7730d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fb4e24dd4afa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，95301e3fe756 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，feb20d49daaa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5d88c7cac1e1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b96f139e5a4 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f30b184a6d7e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，588537a1d991 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，def9650363fb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a6da8eac2a20 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f47a2382af58 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，daee23b481fa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，83e939fabdbc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，12f4214a667a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5b7d32b72a20 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7342b593335 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3d09d7751b9a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，1096602f6848 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f98862896ad5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，3126005617c5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，067eba002e4b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，144fd3cdda43 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8261203b8364 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，794d85eaa297 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，81c7da0ed9c8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f460f2bba557 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，adf99e7e0ea7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d2ffb1032804 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d61e1d65676c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0f416a3bcfdb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，600b738e7ceb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，548ee5477847 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0d843ba267d3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d513b8bf585c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d86fea97b6a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d22bcff8f3f3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8304ee7520ce 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0d4670aca00f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，56f62aa9be42 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a14d9349a719 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a8ff3155712b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，39b4ee0e5a3a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b7151f4c1b94 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，c52a44e663a9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，89896f7d7ffc 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8b68d646bbe1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d81d221912d5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，5949db3fef10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f08c7f67374 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 93
- Reviewed findings: 6
- Validation artifacts: 0
- Evidence graphs: 93
- Evidence ledger entries: 207

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 97 | 30.72s | Rule scanner completed with 97 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\spring-framework\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 46 | 90.75s | Semgrep completed with 46 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\spring-framework\tool-execution\semgrep-execution.json |
| gitleaks | completed | 3 | 2.88s | Gitleaks completed with 3 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\spring-framework\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Insecure Deserialization | `spring-context/src/testFixtures/java/org/springframework/context/testfixture/AbstractApplicationContextTests.java` | 167 | 不安全反序列化可能触发代码执行 | Rejected | 0.33 |
| Critical | priority | Insecure Deserialization | `spring-core/src/main/java/org/springframework/util/SerializationUtils.java` | 66 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java` | 64 | 不安全反序列化可能触发代码执行 | Rejected | 0.33 |
| Critical | priority | Insecure Deserialization | `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java` | 78 | 不安全反序列化可能触发代码执行 | Needs Review | 0.50 |
| High | review | CWE-502: Deserialization of Untrusted Data | `spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java` | 37 | Using an arbitrary object ('RemoteInvocation invocation') with Java RMI is an insecure deserialization vulnerability. This object can be manipulated by a malicious actor allowing them to execute code on your system. Instead, use an integer ID to look up your object, or consider alternative serialization schemes such as JSON. | Needs Review | 0.50 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java` | 162 | DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false. | Needs Review | 0.50 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java` | 359 | DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "". | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java` | 440 | DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "". | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-web/src/main/java/org/springframework/http/converter/xml/AbstractXmlHttpMessageConverter.java` | 105 | DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "". | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java` | 176 | DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false. | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java` | 269 | DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "". | Needs Verification | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/gradle-wrapper-validation.yml` | 9 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/gradle-wrapper-validation.yml` | 10 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-beans/src/main/java/org/springframework/beans/factory/groovy/GroovyBeanDefinitionReader.java` | 270 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java` | 115 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java` | 118 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-context/src/main/java/org/springframework/scripting/support/StandardScriptEvaluator.java` | 140 | Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-context/src/main/java/org/springframework/scripting/support/StandardScriptFactory.java` | 189 | Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/asm/ClassWriter.java` | 1017 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/asm/ClassWriter.java` | 1023 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java` | 269 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java` | 275 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java` | 290 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java` | 593 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/core/annotation/SynthesizedMergedAnnotationInvocationHandler.java` | 319 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/util/ClassUtils.java` | 284 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-core/src/main/java/org/springframework/util/ClassUtils.java` | 292 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-jcl/src/main/java/org/apache/commons/logging/LogAdapter.java` | 107 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `spring-jdbc/src/main/java/org/springframework/jdbc/core/support/JdbcBeanDefinitionReader.java` | 110 | Detected a string argument from a public method contract in a raw SQL statement. This could lead to SQL injection if variables in the SQL statement are not properly sanitized. Use a prepared statements (java.sql.PreparedStatement) instead. You can obtain a PreparedStatement using 'connection.prepareStatement'. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `spring-jdbc/src/main/java/org/springframework/jdbc/datasource/DriverManagerDataSource.java` | 128 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `spring-jdbc/src/main/java/org/springframework/jdbc/support/incrementer/MySQLMaxValueIncrementer.java` | 148 | Detected a formatted string in a SQL statement. This could lead to SQL injection if variables in the SQL statement are not properly sanitized. Use a prepared statements (java.sql.PreparedStatement) instead. You can obtain a PreparedStatement using 'connection.prepareStatement'. | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java` | 154 | A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);' | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java` | 154 | A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'clientCookie.setSecure(true);' | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java` | 90 | A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);' | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java` | 90 | A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);' | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java` | 197 | A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);' | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java` | 197 | A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);' | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java` | 222 | A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);' | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java` | 222 | A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);' | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-webflux/src/main/java/org/springframework/web/reactive/result/view/script/ScriptTemplateView.java` | 340 | Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `spring-webmvc/src/main/java/org/springframework/web/servlet/view/script/ScriptTemplateView.java` | 395 | Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability. | Candidate | 0.33 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java` | 496 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java` | 524 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/ByteVector.java` | 358 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/ClassReader.java` | 92 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/ClassReader.java` | 3437 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/ClassWriter.java` | 477 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/MethodWriter.java` | 1643 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/SymbolTable.java` | 409 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/asm/TypePath.java` | 197 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/cglib/core/KeyFactory.java` | 306 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/core/codec/AbstractDataBufferDecoder.java` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java` | 254 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java` | 268 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java` | 418 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/ConcurrentReferenceHashMap.java` | 185 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/ResizableByteArrayOutputStream.java` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/StopWatch.java` | 322 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/StringUtils.java` | 1304 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/unit/DataSize.java` | 68 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/unit/DataSize.java` | 73 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-core/src/main/java/org/springframework/util/unit/DataSize.java` | 78 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-expression/src/main/java/org/springframework/expression/spel/ast/ConstructorReference.java` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-jdbc/src/main/java/org/springframework/jdbc/core/JdbcTemplate.java` | 1140 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/DefaultStompSession.java` | 501 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java` | 96 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java` | 1005 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-test/src/main/java/org/springframework/mock/web/MockAsyncContext.java` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/FormHttpMessageReader.java` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/json/AbstractJackson2Decoder.java` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/multipart/SynchronossPartHttpMessageReader.java` | 89 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/protobuf/ProtobufDecoder.java` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/xml/Jaxb2XmlDecoder.java` | 92 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/http/codec/xml/XmlEventDecoder.java` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/remoting/httpinvoker/HttpComponentsHttpInvokerRequestExecutor.java` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-web/src/main/java/org/springframework/web/server/session/InMemoryWebSessionStore.java` | 311 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java` | 238 | Default session middleware settings: `setSecure` not set to true. This ensures that the cookie is sent only over HTTPS to prevent cross-site scripting attacks. | Candidate | 0.33 |
| Medium | context | Integer Overflow | `spring-web/src/testFixtures/java/org/springframework/web/testfixture/servlet/MockAsyncContext.java` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-webflux/src/main/java/org/springframework/web/reactive/socket/adapter/NettyWebSocketSessionSupport.java` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | CWE-200: Exposure of Sensitive Information to an Unauthorized Actor | `spring-webmvc/src/main/java/org/springframework/web/servlet/tags/UrlTag.java` | 268 | URL rewriting has significant security risks. Since session ID appears in the URL, it may be easily seen by third parties. | Candidate | 0.33 |
| Medium | context | CWE-200: Exposure of Sensitive Information to an Unauthorized Actor | `spring-webmvc/src/main/java/org/springframework/web/servlet/view/RedirectView.java` | 611 | URL rewriting has significant security risks. Since session ID appears in the URL, it may be easily seen by third parties. | Candidate | 0.33 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java` | 100 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java` | 92 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/messaging/WebSocketStompClient.java` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `spring-websocket/src/main/java/org/springframework/web/socket/sockjs/support/AbstractSockJsService.java` | 86 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. 不安全反序列化可能触发代码执行

- Finding ID: `217b7c969daf`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `spring-context/src/testFixtures/java/org/springframework/context/testfixture/AbstractApplicationContextTests.java:167`
- Scanner: multi-scanner

```text
event = (MyEvent) new ObjectInputStream(new ByteArrayInputStream(
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-context/src/testFixtures/java/org/springframework/context/testfixture/AbstractApplicationContextTests.java:167 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 该代码位于测试类中，反序列化的数据来源于同一测试方法内序列化的受控对象，不存在外部不可信输入。测试代码不会被编译进生产发布包，因此无实际安全风险。 |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | spring-context/src/testFixtures/java/org/springframework/context/testfixture/AbstractApplicationContextTests.java:167 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 该代码位于测试类中，反序列化的数据来源于同一测试方法内序列化的受控对象，不存在外部不可信输入。测试代码不会被编译进生产发布包，因此无实际安全风险。 |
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
- Rationale: 该代码位于测试类中，反序列化的数据来源于同一测试方法内序列化的受控对象，不存在外部不可信输入。测试代码不会被编译进生产发布包，因此无实际安全风险。
- Risk adjustment: 从 Critical 降级为 Informational，因为该反序列化操作仅存在于测试代码中，且数据流完全受控，无实际安全风险

Review evidence chain:

- 第一轮判断: 该代码位于测试夹具（testFixtures）中，且仅用于验证事件对象序列化与反序列化后的状态一致性（SPR-10945）。反序列化的数据来源于同一测试函数内刚刚序列化的受控对象，而非外部不可信输入，因此不存在被攻击者利用触发代码执行的风险。
- 第二轮质疑: 第一轮结论正确，但需进一步确认：该代码位于测试目录，且反序列化数据完全受控，无外部输入。然而，需检查是否可能通过其他路径（如测试框架的扩展机制）被意外引入生产环境。当前证据表明无实际风险。
- 文件路径为 src/test/java 下的测试类，非生产代码
- 反序列化输入流由同一方法内序列化的 ByteArrayOutputStream 构造，数据源完全受控
- 代码注释明确说明测试目的为验证 SPR-10945 修复后的序列化事件状态
- 构建配置通常将 test 源码集限制为 testImplementation 范围，不会打包到生产 jar 中

Validation plan:

- 检查项目构建配置（如 build.gradle 或 pom.xml），确认 test 源码集是否被排除在生产 jar 之外
- 验证生产 jar 中是否包含该类文件（如解压 jar 检查）
- 确认无其他生产代码引用该测试类或通过反射等方式调用

Possible false-positive conditions:

- 扫描器未区分测试代码与生产代码，导致误报
- 扫描器未进行数据流分析，未识别出反序列化数据源为本地受控对象
- 即使存在反序列化漏洞，攻击者也无法控制输入数据
- 扫描器未区分测试代码与生产代码，导致误报
- 扫描器未进行数据流分析，未识别出反序列化数据源为本地受控对象
- 即使存在反序列化漏洞，攻击者也无法控制输入数据

### 2. 不安全反序列化可能触发代码执行

- Finding ID: `467472e7eab8`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `spring-core/src/main/java/org/springframework/util/SerializationUtils.java:66`
- Scanner: multi-scanner

```text
try (ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(bytes))) {
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-core/src/main/java/org/springframework/util/SerializationUtils.java:66 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | SerializationUtils.deserialize 直接调用 ObjectInputStream.readObject() 且无过滤，属于危险 API。但当前证据仅显示代码本身存在风险，未发现从外部输入到该方法的调用链。数据流线索仅涉及测试资源中的 Jython 脚本，与 SerializationUtils 无关。Spring 框架核心模块中，该工具类可能仅用于内部可信数据，实际利用需业务代码显式调用。因此，缺乏 source-to-sink 可达证据，需人工审查实际调用场景。 |
| 缺少类型校验或沙箱隔离 | Unknown | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/SerializationUtils.java:66 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Unknown | medium | SerializationUtils.deserialize 直接调用 ObjectInputStream.readObject() 且无过滤，属于危险 API。但当前证据仅显示代码本身存在风险，未发现从外部输入到该方法的调用链。数据流线索仅涉及测试资源中的 Jython 脚本，与 SerializationUtils 无关。Spring 框架核心模块中，该工具类可能仅用于内部可信数据，实际利用需业务代码显式调用。因此，缺乏 source-to-sink 可达证据，需人工审查实际调用场景。 |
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
- Rationale: SerializationUtils.deserialize 直接调用 ObjectInputStream.readObject() 且无过滤，属于危险 API。但当前证据仅显示代码本身存在风险，未发现从外部输入到该方法的调用链。数据流线索仅涉及测试资源中的 Jython 脚本，与 SerializationUtils 无关。Spring 框架核心模块中，该工具类可能仅用于内部可信数据，实际利用需业务代码显式调用。因此，缺乏 source-to-sink 可达证据，需人工审查实际调用场景。
- Risk adjustment: 严重等级维持 Critical，但实际可利用性取决于调用链，需人工确认后调整。

Review evidence chain:

- 第一轮判断: 代码直接使用了 ObjectInputStream.readObject() 进行原生 Java 反序列化，且未实现任何白名单过滤机制（如 ObjectInputFilter），符合不安全反序列化漏洞的典型特征。虽然该漏洞的最终可利用性取决于外部是否有不可信数据传入此工具类，但该 API 本身属于危险接收器，极易被业务代码误用导致 RCE。
- 第二轮质疑: 第一轮结论认为 SerializationUtils.deserialize 是危险 API 且可能被误用，但缺乏实际调用链证据。数据流线索仅涉及测试资源中的 Jython 脚本，未指向 SerializationUtils。代码上下文显示该方法接收 byte[] 参数，但未提供任何调用方信息。在 Spring 框架中，该工具类可能仅用于内部序列化缓存或会话，且 Spring 已提供更安全的替代方案（如 JdkSerializationRedisSerializer 配合过滤器）。此外，Spring 框架本身不直接暴露反序列化端点，实际利用需要业务代码显式调用。因此，虽然代码本身存在风险，但缺乏可达路径证据，需人工审查实际调用场景。
- spring-core/src/main/java/org/springframework/util/SerializationUtils.java:66-67 直接实例化 ObjectInputStream 并调用 readObject()，无任何过滤
- 方法签名 deserialize(@Nullable byte[] bytes) 接收外部可控的 byte 数组，但未发现从不可信源（如 HTTP 请求）传入的调用链
- 数据流样本中仅包含测试资源中的 Jython 脚本调用，与 SerializationUtils 无关
- 入口点样本为 Spring 注解定义，未发现直接路由到 deserialize 的端点

Validation plan:

- 使用代码搜索工具（如 grep）在项目内搜索所有调用 SerializationUtils.deserialize 的位置，列出调用方及其数据来源
- 对每个调用点，分析传入的 byte[] 是否可能来自外部不可信输入（如 HTTP 请求体、消息队列、文件上传等）
- 若发现外部可控路径，构造无害 Payload（如 URLDNS）进行反序列化验证，确认代码路径可达且无过滤
- 检查运行环境是否配置了全局反序列化过滤器（如 jdk.serialFilter），评估其缓解效果

Possible false-positive conditions:

- 如果所有调用点传入的字节数组均来自可信内部源（如本地缓存、硬编码），则实际风险极低
- Spring 框架本身不提供直接反序列化端点，需业务代码显式调用，因此漏洞存在但利用条件苛刻
- 高版本 JDK 默认可能启用反序列化过滤器，降低利用可能性
- 如果所有调用点传入的字节数组均来自可信内部源（如本地缓存、硬编码），则实际风险极低
- Spring 框架本身不提供直接反序列化端点，需业务代码显式调用，因此漏洞存在但利用条件苛刻
- 高版本 JDK 默认可能启用反序列化过滤器，降低利用可能性

### 3. 不安全反序列化可能触发代码执行

- Finding ID: `bf1b5ee52451`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:64`
- Scanner: multi-scanner

```text
try (ObjectInputStream ois = new ObjectInputStream(is)) {
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:64 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 代码位于 testFixtures 目录，属于测试辅助工具，不参与生产环境运行。反序列化的数据来源于同一方法内刚序列化的已知安全对象，数据流完全受控，无外部不可信输入。因此不存在被攻击者利用的风险。 |
| 缺少类型校验或沙箱隔离 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:64 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 代码位于 testFixtures 目录，属于测试辅助工具，不参与生产环境运行。反序列化的数据来源于同一方法内刚序列化的已知安全对象，数据流完全受控，无外部不可信输入。因此不存在被攻击者利用的风险。 |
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
- Rationale: 代码位于 testFixtures 目录，属于测试辅助工具，不参与生产环境运行。反序列化的数据来源于同一方法内刚序列化的已知安全对象，数据流完全受控，无外部不可信输入。因此不存在被攻击者利用的风险。
- Risk adjustment: 从 Critical 降级为 Informational 或忽略，因为该缺陷仅存在于测试代码中，且数据流完全受控，不具备实际安全威胁

Review evidence chain:

- 第一轮判断: 该代码位于 testFixtures 目录下，属于测试辅助工具，而非生产环境代码。该方法仅用于在测试中验证对象的可序列化性，其反序列化的数据来源于同方法内刚序列化的已知安全对象，不接受任何外部不可信输入，因此不存在被攻击者利用触发代码执行的风险。
- 第二轮质疑: 代码位于 testFixtures 目录，属于测试辅助工具，不参与生产环境运行。反序列化的数据来源于同一方法内刚序列化的已知安全对象，数据流完全受控，无外部不可信输入。因此不存在被攻击者利用的风险。
- 文件路径位于 src/testFixtures/java 下，表明此代码仅在测试阶段使用，不会打包进生产环境的最终产物
- ObjectInputStream 读取的数据来源于同一方法内 ByteArrayOutputStream 生成的字节数组，数据流完全受控，无外部输入源
- 方法命名为 serializeAndDeserialize，其设计意图是作为测试工具验证对象的序列化与反序列化一致性，而非处理不可信数据

Validation plan:

- 在项目根目录执行 grep -r "SerializationTestUtils" --include=*.java，确认所有调用点均位于 src/test 或 src/testFixtures 目录下，无生产代码引用
- 检查项目的构建配置（如 build.gradle 或 pom.xml），确认 testFixtures 源码集的依赖范围被严格限制为 testImplementation 或 testFixturesApi，不会随主项目发布

Possible false-positive conditions:

- 代码位于测试辅助目录，不参与生产环境运行
- 反序列化的输入完全由同方法内的序列化操作产生，数据流闭环且受控，不存在不可信输入源
- 代码位于测试辅助目录，不参与生产环境运行
- 反序列化的输入完全由同方法内的序列化操作产生，数据流闭环且受控，不存在不可信输入源

### 4. 不安全反序列化可能触发代码执行

- Finding ID: `3c65f1e51345`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:78`
- Scanner: multi-scanner

```text
try (ObjectInputStream ois = new ObjectInputStream(is)) {
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:78 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少类型校验或沙箱隔离 | Supported | knowledge-base-agent | CVE-2021-21351: XStream deserialization vulnerability allows remote code execution via crafted XML payloads that instantiate arbitrary classes on the JVM. Fixed in: 1.4.16 Affected: XStream |
| 验证反序列化是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:78 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2017-9805: Insecure deserialization in Apache Struts REST plugin via XStream allows remote code execution when processing XML payloads. Fixed in: 2.5.12 Affected: Apache Struts |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2021-21351: XStream deserialization vulnerability allows remote code execution via crafted XML payloads that instantiate arbitrary classes on the JVM. Fixed in: 1.4.16 Affected: XStream |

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

- 扫描器 `multi-scanner` 在 `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:78` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. Using an arbitrary object ('RemoteInvocation invocation') with Java RMI is an insecure deserialization vulnerability. This object can be manipulated by a malicious actor allowing them to execute code on your system. Instead, use an integer ID to look up your object, or consider alternative serialization schemes such as JSON.

- Finding ID: `e268525469ce`
- Category: CWE-502: Deserialization of Untrusted Data
- Severity: High
- Confidence: Medium
- Location: `spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java:37`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `java.rmi.security.server-dangerous-object-deserialization.server-dangerous-object-deserialization` matched this code location. | semgrep: Semgrep rule `java.rmi.security.server-dangerous-class-deserialization.server-dangerous-class-deserialization` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `java.rmi.security.server-dangerous-object-deserialization.server-dangerous-object-deserialization` matched this code location. \| semgrep: Semgrep rule `java.rmi.security.server-dangerous-class-deserialization.server-dangerous-class-deserialization` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-594: When the J2EE container attempts to write unserializable objects to disk there is no guarantee that the process will complete successfully. In heavy load conditions, most J2EE application frameworks f |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java:37 |
| multi-scanner | risky_sink | Supported | low | semgrep: Semgrep rule `java.rmi.security.server-dangerous-object-deserialization.server-dangerous-object-deserialization` matched this code location. \| semgrep: Semgrep rule `java.rmi.security.server-dangerous-class-deserialization.server-dangerous-class-deserialization` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2015-4852: Insecure deserialization in Oracle WebLogic Server via T3 protocol allows remote code execution through crafted serialized Java objects. Fixed in: see Oracle Critical Patch Update Affected: Oracle Web |
| knowledge-base-agent | missing_guard | Supported | low | CVE-2020-9484: Insecure deserialization in Apache Tomcat session persistence allows remote code execution when a attacker can control the contents of the session persistence file. Fixed in: 10.0.0-M5, 9.0.35, 8.5.55 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-594: When the J2EE container attempts to write unserializable objects to disk there is no guarantee that the process will complete successfully. In heavy load conditions, most J2EE application frameworks f |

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

- 扫描器 `multi-scanner` 在 `spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java:37` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false.

- Finding ID: `32c4ca8d7792`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java:162`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java:162 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-24: The product uses external input to construct a pathname that should be within a restricted directory, but it does not properly neutralize "../" sequences that can resolve to a location that is outside |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java:162 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-611: The product processes an XML document that can contain XML entities with URIs that resolve to documents outside of the intended sphere of control, causing the product to embed incorrect documents into |
| knowledge-base-agent | missing_guard | Supported | low | CWE-25: The product uses external input to construct a pathname that should be within a restricted directory, but it does not properly neutralize "/../" sequences that can resolve to a location that is outsid |
| knowledge-base-agent | missing_guard | Supported | low | CWE-24: The product uses external input to construct a pathname that should be within a restricted directory, but it does not properly neutralize "../" sequences that can resolve to a location that is outside |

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

- 扫描器 `semgrep` 在 `spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java:162` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 7. DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "".

- Finding ID: `ee0e7100a30d`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java:359`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java:359 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java:359 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | ast_analysis | controllable_source | low | 0.33 → 0.33 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 8. DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "".

- Finding ID: `370146dd24fc`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java:440`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java:440 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-oxm/src/main/java/org/springframework/oxm/jibx/JibxMarshaller.java:440 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "".

- Finding ID: `8172eb1ac497`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/converter/xml/AbstractXmlHttpMessageConverter.java:105`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/converter/xml/AbstractXmlHttpMessageConverter.java:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/converter/xml/AbstractXmlHttpMessageConverter.java:105 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false.

- Finding ID: `f81cd41e0e79`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java:176`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java:176 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java:176 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. DOCTYPE declarations are enabled for this TransformerFactory. This is vulnerable to XML external entity attacks. Disable this by setting the attributes "accessExternalDTD" and "accessExternalStylesheet" to "".

- Finding ID: `4574c25c3107`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java:269`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java:269 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/converter/xml/SourceHttpMessageConverter.java:269 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.transformerfactory-dtds-not-disabled.transformerfactory-dtds-not-disabled` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `75a26ae38ab2`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/gradle-wrapper-validation.yml:9`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/gradle-wrapper-validation.yml:9 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/gradle-wrapper-validation.yml:9 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6b4724e52ffb`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/gradle-wrapper-validation.yml:10`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/gradle-wrapper-validation.yml:10 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | .github/workflows/gradle-wrapper-validation.yml:10 |
| semgrep | risky_sink | Supported | low | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `058b97841060`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-beans/src/main/java/org/springframework/beans/factory/groovy/GroovyBeanDefinitionReader.java:270`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-beans/src/main/java/org/springframework/beans/factory/groovy/GroovyBeanDefinitionReader.java:270 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-beans/src/main/java/org/springframework/beans/factory/groovy/GroovyBeanDefinitionReader.java:270 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `1f252f3d4ecc`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java:115`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java:115 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java:115 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `c37bc38affa1`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java:118`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java:118 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-context/src/main/java/org/springframework/scripting/groovy/GroovyScriptEvaluator.java:118 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.dangerous-groovy-shell.dangerous-groovy-shell` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability.

- Finding ID: `b3f9e5c00e87`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-context/src/main/java/org/springframework/scripting/support/StandardScriptEvaluator.java:140`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-context/src/main/java/org/springframework/scripting/support/StandardScriptEvaluator.java:140 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-context/src/main/java/org/springframework/scripting/support/StandardScriptEvaluator.java:140 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability.

- Finding ID: `e1da13193f7a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-context/src/main/java/org/springframework/scripting/support/StandardScriptFactory.java:189`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-context/src/main/java/org/springframework/scripting/support/StandardScriptFactory.java:189 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-context/src/main/java/org/springframework/scripting/support/StandardScriptFactory.java:189 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `7c42dabcae60`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/asm/ClassWriter.java:1017`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/asm/ClassWriter.java:1017 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/asm/ClassWriter.java:1017 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `c7824ed264e8`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/asm/ClassWriter.java:1023`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/asm/ClassWriter.java:1023 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/asm/ClassWriter.java:1023 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `c0231ee6cb05`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:269`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:269 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:269 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `e53f27a121c2`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:275`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:275 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:275 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `b876502a6dab`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:290`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:290 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:290 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `1253f88be617`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:593`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:593 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/cglib/core/ReflectUtils.java:593 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `28110bdcb5a6`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/core/annotation/SynthesizedMergedAnnotationInvocationHandler.java:319`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/core/annotation/SynthesizedMergedAnnotationInvocationHandler.java:319 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/core/annotation/SynthesizedMergedAnnotationInvocationHandler.java:319 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `1db8d2c3c968`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/util/ClassUtils.java:284`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/util/ClassUtils.java:284 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/util/ClassUtils.java:284 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `9da4ed11e93d`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-core/src/main/java/org/springframework/util/ClassUtils.java:292`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-core/src/main/java/org/springframework/util/ClassUtils.java:292 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-core/src/main/java/org/springframework/util/ClassUtils.java:292 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `153f3094a2bf`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-jcl/src/main/java/org/apache/commons/logging/LogAdapter.java:107`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-jcl/src/main/java/org/apache/commons/logging/LogAdapter.java:107 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-jcl/src/main/java/org/apache/commons/logging/LogAdapter.java:107 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. Detected a string argument from a public method contract in a raw SQL statement. This could lead to SQL injection if variables in the SQL statement are not properly sanitized. Use a prepared statements (java.sql.PreparedStatement) instead. You can obtain a PreparedStatement using 'connection.prepareStatement'.

- Finding ID: `57c5e6d1548a`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-jdbc/src/main/java/org/springframework/jdbc/core/support/JdbcBeanDefinitionReader.java:110`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.spring.security.audit.spring-sqli.spring-sqli` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-jdbc/src/main/java/org/springframework/jdbc/core/support/JdbcBeanDefinitionReader.java:110 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.spring.security.audit.spring-sqli.spring-sqli` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-jdbc/src/main/java/org/springframework/jdbc/core/support/JdbcBeanDefinitionReader.java:110 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.spring.security.audit.spring-sqli.spring-sqli` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `7a1bd1d8645a`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-jdbc/src/main/java/org/springframework/jdbc/datasource/DriverManagerDataSource.java:128`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-jdbc/src/main/java/org/springframework/jdbc/datasource/DriverManagerDataSource.java:128 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-jdbc/src/main/java/org/springframework/jdbc/datasource/DriverManagerDataSource.java:128 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. Detected a formatted string in a SQL statement. This could lead to SQL injection if variables in the SQL statement are not properly sanitized. Use a prepared statements (java.sql.PreparedStatement) instead. You can obtain a PreparedStatement using 'connection.prepareStatement'.

- Finding ID: `a898222f0d28`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-jdbc/src/main/java/org/springframework/jdbc/support/incrementer/MySQLMaxValueIncrementer.java:148`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.sqli.jdbc-sqli.jdbc-sqli` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-jdbc/src/main/java/org/springframework/jdbc/support/incrementer/MySQLMaxValueIncrementer.java:148 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.sqli.jdbc-sqli.jdbc-sqli` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-jdbc/src/main/java/org/springframework/jdbc/support/incrementer/MySQLMaxValueIncrementer.java:148 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.sqli.jdbc-sqli.jdbc-sqli` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);'

- Finding ID: `bf4e3214eebf`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java:154`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java:154 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java:154 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'clientCookie.setSecure(true);'

- Finding ID: `2860148fd36e`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java:154`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java:154 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/client/reactive/HttpComponentsClientHttpRequest.java:154 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);'

- Finding ID: `c91d1f57c736`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java:90`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java:90 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java:90 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);'

- Finding ID: `93ab4fb0ea07`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java:90`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java:90 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/http/server/reactive/ServerHttpResponseDecorator.java:90 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);'

- Finding ID: `cc5b8e631320`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:197`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:197 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:197 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);'

- Finding ID: `2f3c10a40b13`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:197`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:197 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:197 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);'

- Finding ID: `a0280a88eca0`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:222`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:222 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:222 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);'

- Finding ID: `2ee5c3087cd7`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:222`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:222 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:222 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability.

- Finding ID: `950fdf4f365c`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-webflux/src/main/java/org/springframework/web/reactive/result/view/script/ScriptTemplateView.java:340`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-webflux/src/main/java/org/springframework/web/reactive/result/view/script/ScriptTemplateView.java:340 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-webflux/src/main/java/org/springframework/web/reactive/result/view/script/ScriptTemplateView.java:340 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. Detected potential code injection using ScriptEngine. Ensure user-controlled data cannot enter '.eval()', otherwise, this is a code injection vulnerability.

- Finding ID: `4213a86c507a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `spring-webmvc/src/main/java/org/springframework/web/servlet/view/script/ScriptTemplateView.java:395`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-webmvc/src/main/java/org/springframework/web/servlet/view/script/ScriptTemplateView.java:395 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-webmvc/src/main/java/org/springframework/web/servlet/view/script/ScriptTemplateView.java:395 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.script-engine-injection.script-engine-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. 整数运算可能溢出

- Finding ID: `19c350928ccb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java:496`
- Scanner: rule-based-scanner

```text
int attributeSize = 7 + 2 * annotableParameterCount;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java:496 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java:496 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. 整数运算可能溢出

- Finding ID: `f22e192e2f74`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java:524`
- Scanner: rule-based-scanner

```text
int attributeLength = 1 + 2 * annotableParameterCount;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java:524 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/AnnotationWriter.java:524 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. 整数运算可能溢出

- Finding ID: `6ce3017f2207`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/ByteVector.java:358`
- Scanner: rule-based-scanner

```text
int doubleCapacity = 2 * data.length;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/ByteVector.java:358 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/ByteVector.java:358 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. 整数运算可能溢出

- Finding ID: `517c6de7730d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/ClassReader.java:92`
- Scanner: rule-based-scanner

```text
private static final int MAX_BUFFER_SIZE = 1024 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/ClassReader.java:92 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/ClassReader.java:92 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. 整数运算可能溢出

- Finding ID: `fb4e24dd4afa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/ClassReader.java:3437`
- Scanner: rule-based-scanner

```text
int currentOffset = header + 8 + readUnsignedShort(header + 6) * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/ClassReader.java:3437 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/ClassReader.java:3437 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. 整数运算可能溢出

- Finding ID: `95301e3fe756`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/ClassWriter.java:477`
- Scanner: rule-based-scanner

```text
int size = 24 + 2 * interfaceCount;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/ClassWriter.java:477 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/ClassWriter.java:477 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. 整数运算可能溢出

- Finding ID: `feb20d49daaa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/MethodWriter.java:1643`
- Scanner: rule-based-scanner

```text
int frameIndex = visitFrameStart(startOffset, /* numLocal = */ 0, /* numStack = */ 1);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/MethodWriter.java:1643 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/MethodWriter.java:1643 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. 整数运算可能溢出

- Finding ID: `5d88c7cac1e1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/SymbolTable.java:409`
- Scanner: rule-based-scanner

```text
int newCapacity = currentCapacity * 2 + 1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/SymbolTable.java:409 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/SymbolTable.java:409 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. 整数运算可能溢出

- Finding ID: `4b96f139e5a4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/asm/TypePath.java:197`
- Scanner: rule-based-scanner

```text
int length = typePath.typePathContainer[typePath.typePathOffset] * 2 + 1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/asm/TypePath.java:197 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/asm/TypePath.java:197 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. 整数运算可能溢出

- Finding ID: `f30b184a6d7e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/cglib/core/KeyFactory.java:306`
- Scanner: rule-based-scanner

```text
int hm = (multiplier != 0) ? multiplier : PRIMES[(Math.abs(seed * 13) % PRIMES.length)];
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/cglib/core/KeyFactory.java:306 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/cglib/core/KeyFactory.java:306 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. 整数运算可能溢出

- Finding ID: `588537a1d991`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/core/codec/AbstractDataBufferDecoder.java:51`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/core/codec/AbstractDataBufferDecoder.java:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/core/codec/AbstractDataBufferDecoder.java:51 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. 整数运算可能溢出

- Finding ID: `def9650363fb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java:254`
- Scanner: rule-based-scanner

```text
int estimatedSize = (int) (inBuffer.remaining() * charsetEncoder.averageBytesPerChar());
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java:254 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java:254 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. 整数运算可能溢出

- Finding ID: `a6da8eac2a20`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java:268`
- Scanner: rule-based-scanner

```text
int maximumSize = (int) (inBuffer.remaining() * charsetEncoder.maxBytesPerChar());
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java:268 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/core/io/buffer/DataBuffer.java:268 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. 整数运算可能溢出

- Finding ID: `f47a2382af58`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java:50`
- Scanner: rule-based-scanner

```text
private static final int CAPACITY_THRESHOLD = 1024 * 1024 * 4;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java:50 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. 整数运算可能溢出

- Finding ID: `daee23b481fa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java:418`
- Scanner: rule-based-scanner

```text
int newCapacity = neededCapacity / CAPACITY_THRESHOLD * CAPACITY_THRESHOLD;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java:418 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/core/io/buffer/DefaultDataBuffer.java:418 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. 整数运算可能溢出

- Finding ID: `83e939fabdbc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/ConcurrentReferenceHashMap.java:185`
- Scanner: rule-based-scanner

```text
int resizeThreshold = (int) (initialSize * getLoadFactor());
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/ConcurrentReferenceHashMap.java:185 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/ConcurrentReferenceHashMap.java:185 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. 整数运算可能溢出

- Finding ID: `12f4214a667a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/ResizableByteArrayOutputStream.java:86`
- Scanner: rule-based-scanner

```text
int newCapacity = Math.max(this.buf.length * 2, this.count + additionalCapacity);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/ResizableByteArrayOutputStream.java:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/ResizableByteArrayOutputStream.java:86 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. 整数运算可能溢出

- Finding ID: `5b7d32b72a20`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/StopWatch.java:322`
- Scanner: rule-based-scanner

```text
long percent = Math.round(100.0 * task.getTimeNanos() / getTotalTimeNanos());
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/StopWatch.java:322 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/StopWatch.java:322 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. 整数运算可能溢出

- Finding ID: `b7342b593335`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/StringUtils.java:1304`
- Scanner: rule-based-scanner

```text
int totalLength = coll.size() * (prefix.length() + suffix.length()) + (coll.size() - 1) * delim.length();
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/StringUtils.java:1304 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/StringUtils.java:1304 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. 整数运算可能溢出

- Finding ID: `3d09d7751b9a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/unit/DataSize.java:68`
- Scanner: rule-based-scanner

```text
private static final long BYTES_PER_MB = BYTES_PER_KB * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/unit/DataSize.java:68 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/unit/DataSize.java:68 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. 整数运算可能溢出

- Finding ID: `1096602f6848`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/unit/DataSize.java:73`
- Scanner: rule-based-scanner

```text
private static final long BYTES_PER_GB = BYTES_PER_MB * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/unit/DataSize.java:73 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/unit/DataSize.java:73 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. 整数运算可能溢出

- Finding ID: `f98862896ad5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-core/src/main/java/org/springframework/util/unit/DataSize.java:78`
- Scanner: rule-based-scanner

```text
private static final long BYTES_PER_TB = BYTES_PER_GB * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-core/src/main/java/org/springframework/util/unit/DataSize.java:78 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-core/src/main/java/org/springframework/util/unit/DataSize.java:78 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. 整数运算可能溢出

- Finding ID: `3126005617c5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-expression/src/main/java/org/springframework/expression/spel/ast/ConstructorReference.java:66`
- Scanner: rule-based-scanner

```text
private static final int MAX_ARRAY_ELEMENTS = 256 * 1024; // 256K
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-expression/src/main/java/org/springframework/expression/spel/ast/ConstructorReference.java:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-expression/src/main/java/org/springframework/expression/spel/ast/ConstructorReference.java:66 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. 整数运算可能溢出

- Finding ID: `067eba002e4b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-jdbc/src/main/java/org/springframework/jdbc/core/JdbcTemplate.java:1140`
- Scanner: rule-based-scanner

```text
int items = n - ((n % batchSize == 0) ? n / batchSize - 1 : (n / batchSize)) * batchSize;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-jdbc/src/main/java/org/springframework/jdbc/core/JdbcTemplate.java:1140 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-jdbc/src/main/java/org/springframework/jdbc/core/JdbcTemplate.java:1140 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. 整数运算可能溢出

- Finding ID: `144fd3cdda43`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/DefaultStompSession.java:501`
- Scanner: rule-based-scanner

```text
long interval = Math.max(connect[1], connected[0]) * HEARTBEAT_MULTIPLIER;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/DefaultStompSession.java:501 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/DefaultStompSession.java:501 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. 整数运算可能溢出

- Finding ID: `8261203b8364`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java:96`
- Scanner: rule-based-scanner

```text
private static final int MAX_TIME_TO_CONNECTED_FRAME = 60 * 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java:96 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java:96 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. 整数运算可能溢出

- Finding ID: `794d85eaa297`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java:1005`
- Scanner: rule-based-scanner

```text
final long interval = Math.max(clientReceiveInterval, serverSendInterval) * HEARTBEAT_MULTIPLIER;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java:1005 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-messaging/src/main/java/org/springframework/messaging/simp/stomp/StompBrokerRelayMessageHandler.java:1005 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. 整数运算可能溢出

- Finding ID: `81c7da0ed9c8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-test/src/main/java/org/springframework/mock/web/MockAsyncContext.java:56`
- Scanner: rule-based-scanner

```text
private long timeout = 10 * 1000L;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-test/src/main/java/org/springframework/mock/web/MockAsyncContext.java:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-test/src/main/java/org/springframework/mock/web/MockAsyncContext.java:56 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. 整数运算可能溢出

- Finding ID: `f460f2bba557`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java:72`
- Scanner: rule-based-scanner

```text
public static final int DEFAULT_MAX_RESPONSE_SIZE = 1024 * 1024 * 10;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java:72 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 71. 整数运算可能溢出

- Finding ID: `adf99e7e0ea7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java:97`
- Scanner: rule-based-scanner

```text
int ioWorkerCount = Runtime.getRuntime().availableProcessors() * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/client/Netty4ClientHttpRequestFactory.java:97 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 72. 整数运算可能溢出

- Finding ID: `d2ffb1032804`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/FormHttpMessageReader.java:66`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/FormHttpMessageReader.java:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/FormHttpMessageReader.java:66 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 73. 整数运算可能溢出

- Finding ID: `d61e1d65676c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/json/AbstractJackson2Decoder.java:66`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/json/AbstractJackson2Decoder.java:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/json/AbstractJackson2Decoder.java:66 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 74. 整数运算可能溢出

- Finding ID: `0f416a3bcfdb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java:64`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java:64 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 75. 整数运算可能溢出

- Finding ID: `600b738e7ceb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java:66`
- Scanner: rule-based-scanner

```text
private int maxHeadersSize = 10 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/multipart/DefaultPartHttpMessageReader.java:66 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 76. 整数运算可能溢出

- Finding ID: `548ee5477847`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/multipart/SynchronossPartHttpMessageReader.java:89`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/multipart/SynchronossPartHttpMessageReader.java:89 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/multipart/SynchronossPartHttpMessageReader.java:89 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 77. 整数运算可能溢出

- Finding ID: `0d843ba267d3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/protobuf/ProtobufDecoder.java:77`
- Scanner: rule-based-scanner

```text
protected static final int DEFAULT_MESSAGE_MAX_SIZE = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/protobuf/ProtobufDecoder.java:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/protobuf/ProtobufDecoder.java:77 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 78. 整数运算可能溢出

- Finding ID: `d513b8bf585c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/xml/Jaxb2XmlDecoder.java:92`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/xml/Jaxb2XmlDecoder.java:92 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/xml/Jaxb2XmlDecoder.java:92 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 79. 整数运算可能溢出

- Finding ID: `8d86fea97b6a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/http/codec/xml/XmlEventDecoder.java:94`
- Scanner: rule-based-scanner

```text
private int maxInMemorySize = 256 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/http/codec/xml/XmlEventDecoder.java:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/http/codec/xml/XmlEventDecoder.java:94 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 80. 整数运算可能溢出

- Finding ID: `d22bcff8f3f3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/remoting/httpinvoker/HttpComponentsHttpInvokerRequestExecutor.java:72`
- Scanner: rule-based-scanner

```text
private static final int DEFAULT_READ_TIMEOUT_MILLISECONDS = (60 * 1000);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/remoting/httpinvoker/HttpComponentsHttpInvokerRequestExecutor.java:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/remoting/httpinvoker/HttpComponentsHttpInvokerRequestExecutor.java:72 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 81. 整数运算可能溢出

- Finding ID: `8304ee7520ce`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/main/java/org/springframework/web/server/session/InMemoryWebSessionStore.java:311`
- Scanner: rule-based-scanner

```text
private static final int CHECK_PERIOD = 60 * 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/main/java/org/springframework/web/server/session/InMemoryWebSessionStore.java:311 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/main/java/org/springframework/web/server/session/InMemoryWebSessionStore.java:311 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 82. Default session middleware settings: `setSecure` not set to true. This ensures that the cookie is sent only over HTTPS to prevent cross-site scripting attacks.

- Finding ID: `0d4670aca00f`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:238`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.servlets.security.cookie-issecure-false.cookie-issecure-false` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:238 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.servlets.security.cookie-issecure-false.cookie-issecure-false` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-web/src/main/java/org/springframework/web/util/CookieGenerator.java:238 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.servlets.security.cookie-issecure-false.cookie-issecure-false` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 83. 整数运算可能溢出

- Finding ID: `56f62aa9be42`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-web/src/testFixtures/java/org/springframework/web/testfixture/servlet/MockAsyncContext.java:56`
- Scanner: rule-based-scanner

```text
private long timeout = 10 * 1000L;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-web/src/testFixtures/java/org/springframework/web/testfixture/servlet/MockAsyncContext.java:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-web/src/testFixtures/java/org/springframework/web/testfixture/servlet/MockAsyncContext.java:56 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 84. 整数运算可能溢出

- Finding ID: `a14d9349a719`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-webflux/src/main/java/org/springframework/web/reactive/socket/adapter/NettyWebSocketSessionSupport.java:50`
- Scanner: rule-based-scanner

```text
public static final int DEFAULT_FRAME_MAX_SIZE = 64 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-webflux/src/main/java/org/springframework/web/reactive/socket/adapter/NettyWebSocketSessionSupport.java:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-webflux/src/main/java/org/springframework/web/reactive/socket/adapter/NettyWebSocketSessionSupport.java:50 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 85. URL rewriting has significant security risks. Since session ID appears in the URL, it may be easily seen by third parties.

- Finding ID: `a8ff3155712b`
- Category: CWE-200: Exposure of Sensitive Information to an Unauthorized Actor
- Severity: Medium
- Confidence: Medium
- Location: `spring-webmvc/src/main/java/org/springframework/web/servlet/tags/UrlTag.java:268`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-webmvc/src/main/java/org/springframework/web/servlet/tags/UrlTag.java:268 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-webmvc/src/main/java/org/springframework/web/servlet/tags/UrlTag.java:268 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 86. URL rewriting has significant security risks. Since session ID appears in the URL, it may be easily seen by third parties.

- Finding ID: `39b4ee0e5a3a`
- Category: CWE-200: Exposure of Sensitive Information to an Unauthorized Actor
- Severity: Medium
- Confidence: Medium
- Location: `spring-webmvc/src/main/java/org/springframework/web/servlet/view/RedirectView.java:611`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-webmvc/src/main/java/org/springframework/web/servlet/view/RedirectView.java:611 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | spring-webmvc/src/main/java/org/springframework/web/servlet/view/RedirectView.java:611 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 87. 整数运算可能溢出

- Finding ID: `b7151f4c1b94`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java:82`
- Scanner: rule-based-scanner

```text
public static final int MINIMUM_WEBSOCKET_MESSAGE_SIZE = 16 * 1024 + 256;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java:82 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 88. 整数运算可能溢出

- Finding ID: `c52a44e663a9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java:100`
- Scanner: rule-based-scanner

```text
private int messageSizeLimit = 64 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java:100 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/messaging/StompSubProtocolHandler.java:100 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 89. 整数运算可能溢出

- Finding ID: `89896f7d7ffc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:72`
- Scanner: rule-based-scanner

```text
private static final int DEFAULT_TIME_TO_FIRST_MESSAGE = 60 * 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:72 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 90. 整数运算可能溢出

- Finding ID: `8b68d646bbe1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:92`
- Scanner: rule-based-scanner

```text
private int sendTimeLimit = 10 * 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:92 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:92 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 91. 整数运算可能溢出

- Finding ID: `d81d221912d5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:94`
- Scanner: rule-based-scanner

```text
private int sendBufferSizeLimit = 512 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/messaging/SubProtocolWebSocketHandler.java:94 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 92. 整数运算可能溢出

- Finding ID: `5949db3fef10`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/messaging/WebSocketStompClient.java:79`
- Scanner: rule-based-scanner

```text
private int inboundMessageSizeLimit = 64 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/messaging/WebSocketStompClient.java:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/messaging/WebSocketStompClient.java:79 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 93. 整数运算可能溢出

- Finding ID: `6f08c7f67374`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `spring-websocket/src/main/java/org/springframework/web/socket/sockjs/support/AbstractSockJsService.java:86`
- Scanner: rule-based-scanner

```text
private int streamBytesLimit = 128 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | spring-websocket/src/main/java/org/springframework/web/socket/sockjs/support/AbstractSockJsService.java:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | spring-websocket/src/main/java/org/springframework/web/socket/sockjs/support/AbstractSockJsService.java:86 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
