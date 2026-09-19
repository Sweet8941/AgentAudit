# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `research`
- Project path: `E:\Code\semester6\AgentAudit\test\struts-main`
- Source files: 1939
- Languages: Java(1925), JavaScript(14)
- Frameworks: Express, Spring
- Dependency files: apps/pom.xml, apps/rest-showcase/pom.xml, apps/showcase/pom.xml, assembly/pom.xml, bom/pom.xml, bundles/admin/pom.xml, bundles/demo/pom.xml, bundles/pom.xml, core/pom.xml, plugins/bean-validation/pom.xml, plugins/cdi/pom.xml, plugins/config-browser/pom.xml, plugins/convention/pom.xml, plugins/dwr/pom.xml, plugins/embeddedjsp/pom.xml, plugins/gxp/pom.xml, plugins/jasperreports/pom.xml, plugins/javatemplates/pom.xml, plugins/jfreechart/pom.xml, plugins/json/pom.xml, plugins/junit/pom.xml, plugins/osgi/pom.xml, plugins/oval/pom.xml, plugins/pell-multipart/pom.xml, plugins/plexus/pom.xml, plugins/pom.xml, plugins/portlet-tiles/pom.xml, plugins/portlet/pom.xml, plugins/rest/pom.xml, plugins/sitegraph/pom.xml, plugins/sitemesh/pom.xml, plugins/spring/pom.xml, plugins/testng/pom.xml, plugins/tiles/pom.xml, pom.xml
- Entry points: 0
- Symbols indexed: 500
- Data-flow facts: 2

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 70
- Critical / High: 5
- Priority triage: 1
- Verified / Confirmed: 0
- Rejected: 2
- Filtering statistics: `{"raw": 90, "after_filter": 75, "after_dedup": 73, "security": 70, "quality": 3, "priority": 1, "review": 4, "context": 65}`
- LLM budget record: `{"total_calls": 9, "total_cost_cny": 0.0368, "total_input_tokens": 16000, "total_output_tokens": 3933, "soft_limit_cny": 40.0, "hard_limit_cny": 40.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {"astron-code-latest": {"calls": 3, "input_tokens": 3116, "output_tokens": 1330, "cost_cny": 0.0}, "deepseek-v4-flash": {"calls": 3, "input_tokens": 5648, "output_tokens": 1525, "cost_cny": 0.0087}, "deepseek-v4-pro": {"calls": 3, "input_tokens": 7236, "output_tokens": 1078, "cost_cny": 0.0281}}, "by_role": {"xfyun:auditor": {"calls": 3, "input_tokens": 3116, "output_tokens": 1330, "cost_cny": 0.0}, "deepseek:critic": {"calls": 3, "input_tokens": 5648, "output_tokens": 1525, "cost_cny": 0.0087}, "deepseek:judge": {"calls": 3, "input_tokens": 7236, "output_tokens": 1078, "cost_cny": 0.0281}}}`
- Cost-aware evidence iterations: 15
- Beam / MCTS candidate searches: 2

## Agent Execution

| Agent | Action | Status | Detail |
| --- | --- | --- | --- |
| memory-agent | audit_memory_retrieved | skipped | 未检索到该项目的审计历史记忆。 |
| recon-agent | repository_analysis | completed | 识别 1939 个源码文件、35 个依赖文件、0 个入口点。 |
| runtime-agent | startup_detection | needs_manual_config | 运行时: unknown / Express; 启动命令: 未识别; Docker: 可用 |
| scanner-agent | static_scan | completed | 产生 70 个候选风险。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | 9ce3a923ae65: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=false_positive/High |
| evidence-planner | iterative_verification | completed | 2b7372d9fdc1: 1 轮迭代，覆盖率 0.33，裁决 Rejected。 |
| llm-auditor-critic-judge | llm_multi_round | completed | target=propagation; cost=high; review=likely_true_positive/Medium |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | bfd59bb5ba20: 3 轮迭代，覆盖率 0.67，裁决 Likely。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 666149ddf958: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 6bada9dcb744: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| safe-validation-agent | safe_validation | completed | target=verification; cost=low; validation=needs_manual_validation/manual_template |
| evidence-planner | iterative_verification | completed | 4f1b6be38903: 1 轮迭代，覆盖率 0.40，裁决 Candidate。 |
| ast-analysis-agent | ast_analysis | no_evidence | target=controllable_source; cost=low; no new evidence was produced |
| knowledge-base-agent | rag_lookup | completed | target=missing_guard; cost=low; evidence_entries=3 |
| heuristic-review-agent | heuristic_review | completed | target=propagation; cost=low; review=needs_manual_review/Low |
| evidence-planner | iterative_verification | completed | 89063aef5fc8: 3 轮迭代，覆盖率 0.50，裁决 Needs Review。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ae9e3a039d7c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4d8700b3e13e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，75c16b1394e1 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4e543243132b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b3879cd2e30c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，dbf821ad1b26 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4ddbf7efbd08 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，90f751a1f8dd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，01f6c6f6a4b7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f65481dfad42 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，444662d86bad 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，feb46be3d3b5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0707a03d4541 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2b7fe3ca7149 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，a0b9948ebea8 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6cbbcd43e7ca 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d497ba9ddf3a 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，bba565673ce9 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，55ab98a20d66 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0a270c88fa60 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，017408204dc3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，565873491d29 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，39acc8c75035 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，990c5fc58fa3 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2e8bf296fe10 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，441cda8efeab 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d9126c536e32 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，60f2aa639de7 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，0bfdab5b21ba 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，707acb9fe2a5 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，16791cfb61cb 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d0ef7f5b6e51 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，39013eff77bf 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4795d540af9f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，ccf36b462482 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，109bafbc2b12 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，cfc3dee2d924 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，87c44f07a49c 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6f07ca2ced8d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d8ce8378f58b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b77772b950b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，198c68fc690f 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b7d500cfe41 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，230e70a667ff 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b331f047eb2 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，65d0c16ba20b 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，6d59121ec1dd 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f679855a2935 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，690e2ed6bfd0 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，15aa9d4bd196 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，313418d76057 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8d8d874991af 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，def35d1ccf8d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，e5c8af675465 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，b2050b7728fa 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，f405fc06dc9e 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，8538afa11aac 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，97ab7edcc52d 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，fffd2859f329 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，2a19b361a041 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，d926462d4c50 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，4b0ae0cb3a72 使用一次性证据图。 |
| evidence-planner | budget_exhausted | skipped | 总迭代预算耗尽，689801e9f778 使用一次性证据图。 |
| report-agent | structured_report | ready | 审计结果已具备 JSON、Markdown、HTML 报告所需数据。 |

## Risk Summary

- Candidate findings: 70
- Reviewed findings: 6
- Validation artifacts: 2
- Evidence graphs: 70
- Evidence ledger entries: 163

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 23 | 7.22s | Rule scanner completed with 23 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\apache-struts\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 67 | 54.84s | Semgrep completed with 67 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\apache-struts\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 1.82s | Gitleaks completed with 0 finding(s). | E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\apache-struts\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| High | priority | Unsafe Evaluation | `core/src/main/resources/org/apache/struts2/static/domTT.js` | 46 | 发现危险动态执行函数 | Rejected | 0.33 |
| Critical | review | RCE | `plugins/sitegraph/src/main/java/org/apache/struts2/sitegraph/SiteGraph.java` | 135 | Java Runtime.exec 可能接收外部输入 | Rejected | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java` | 103 | DOCTYPE declarations are enabled for this SAXParserFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature `http://apache.org/xml/features/disallow-doctype-decl` to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features `http://xml.org/sax/features/external-general-entities` and `http://xml.org/sax/features/external-parameter-entities` to false. NOTE - The previous links are not meant to be clicked. They are the literal config key values that are supposed to be used to disable these features. For more information, see https://semgrep.dev/docs/cheat-sheets/java-xxe/#3a-documentbuilderfactory. | Likely | 0.67 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java` | 1415 | DOCTYPE declarations are enabled for this SAXParserFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature `http://apache.org/xml/features/disallow-doctype-decl` to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features `http://xml.org/sax/features/external-general-entities` and `http://xml.org/sax/features/external-parameter-entities` to false. NOTE - The previous links are not meant to be clicked. They are the literal config key values that are supposed to be used to disable these features. For more information, see https://semgrep.dev/docs/cheat-sheets/java-xxe/#3a-documentbuilderfactory. | Needs Review | 0.50 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java` | 94 | DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false. | Needs Review | 0.50 |
| Medium | context | Insecure Random | `apps/showcase/src/main/java/org/apache/struts2/showcase/hangman/PropertiesVocabSource.java` | 55 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/ActionSupport.java` | 124 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Needs Review | 0.50 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkBasicConverter.java` | 168 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkConverter.java` | 196 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/interceptor/AliasInterceptor.java` | 124 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/interceptor/ParametersInterceptor.java` | 160 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/interceptor/StaticParametersInterceptor.java` | 125 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlUtil.java` | 96 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java` | 80 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java` | 94 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java` | 102 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/spring/SpringProxyableObjectFactory.java` | 53 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/util/ClassLoaderUtil.java` | 171 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/util/LocalizedTextUtil.java` | 448 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java` | 152 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java` | 195 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java` | 90 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java` | 123 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/components/ServletUrlRenderer.java` | 68 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/components/Set.java` | 94 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java` | 346 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java` | 355 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/dispatcher/StrutsRequestWrapper.java` | 72 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/interceptor/CookieInterceptor.java` | 326 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java` | 92 | A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);' | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java` | 92 | A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);' | Candidate | 0.33 |
| Medium | context | CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag | `core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java` | 350 | A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);' | Candidate | 0.33 |
| Medium | context | CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute | `core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java` | 350 | A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);' | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/org/apache/struts2/interceptor/MessageStorePreResultListener.java` | 104 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java` | 275 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java` | 333 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java` | 144 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java` | 213 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-601: URL Redirection to Untrusted Site ('Open Redirect') | `core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java` | 255 | Application redirects to a destination URL specified by a user-supplied parameter that is not validated. This could direct users to malicious locations. Consider using an allowlist to validate URLs. | Candidate | 0.40 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `core/src/main/java/org/apache/struts2/util/StrutsUtil.java` | 127 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/util/TextProviderHelper.java` | 69 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/org/apache/struts2/views/xslt/XSLTResult.java` | 149 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-353: Missing Support for Integrity Check | `core/src/main/resources/org/apache/struts2/interceptor/debugging/webconsole.html` | 27 | This tag is missing an 'integrity' subresource integrity attribute. The 'integrity' attribute allows for the browser to verify that externally hosted files (for example from a CDN) are delivered without unexpected manipulation. Without this attribute, if an attacker can modify the externally hosted resource, this could lead to XSS and other types of attacks. To prevent this, include the base64-encoded cryptographic hash of the resource (file) you’re telling the browser to fetch in the 'integrity' attribute for all externally hosted files. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/JSPLoader.java` | 99 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java` | 62 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java` | 65 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/JspCompilationContext.java` | 225 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Node.java` | 2135 | An expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/TagPluginManager.java` | 107 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Validator.java` | 1511 | An expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/PageContextImpl.java` | 910 | An expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/TagHandlerPool.java` | 53 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/gxp/src/main/java/org/apache/struts2/views/gxp/AbstractGxp.java` | 168 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/jasperreports/src/main/java/org/apache/struts2/views/jasperreports/JasperReportsResult.java` | 244 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java` | 80 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java` | 89 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/SelectHandler.java` | 119 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/json/src/main/java/org/apache/struts2/json/JSONInterceptor.java` | 76 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/json/src/main/java/org/apache/struts2/json/JSONResult.java` | 210 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java` | 325 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') | `plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java` | 335 | If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner. | Candidate | 0.33 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `plugins/tiles/src/main/java/org/apache/struts2/tiles/StrutsAttributeEvaluator.java` | 40 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
| Medium | context | CWE-319: Cleartext Transmission of Sensitive Information | `core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java` | 348 | Default session middleware settings: `setSecure` not set to true. This ensures that the cookie is sent only over HTTPS to prevent cross-site scripting attacks. | Candidate | 0.33 |
| Medium | context | CWE-200: Exposure of Sensitive Information to an Unauthorized Actor | `core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java` | 177 | URL rewriting has significant security risks. Since session ID appears in the URL, it may be easily seen by third parties. | Candidate | 0.33 |
| Medium | context | Integer Overflow | `core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java` | 104 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/Constants.java` | 81 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/PageInfo.java` | 58 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java` | 145 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java` | 164 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. 发现危险动态执行函数

- Finding ID: `9ce3a923ae65`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: High
- Location: `core/src/main/resources/org/apache/struts2/static/domTT.js:46`
- Scanner: multi-scanner

```text
function domLib_getComputedStyle(_37,_38){if(domLib_isIE){var _39=_38.replace(/-(.)/,function(a,b){return b.toUpperCase();});return eval("in_obj.currentStyle."+_39);}else{if(domLib_isKonq){return eval("in_obj.style."+_38);}else{return document.defaultView.getComputedStyle(_37,null).getPropertyValue(_38);}}}
```

Scanner evidence: rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 | semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. | semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location.

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | core/src/main/resources/org/apache/struts2/static/domTT.js:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. \| semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:fallback | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:fallback | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| multi-scanner | location | Supported | low | core/src/main/resources/org/apache/struts2/static/domTT.js:46 |
| multi-scanner | risky_sink | Supported | low | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. \| semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. |
| multi-agent-llm-review-agent:fallback | propagation | Refuted | medium | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| multi-agent-llm-review-agent:fallback | missing_guard | Refuted | medium | 复核智能体给出误报条件和风险调整建议。 |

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

- Reviewer: multi-agent-llm-review-agent:fallback
- Verdict: false_positive
- Confidence: High
- Rationale: 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string.
- Risk adjustment: 从 High 降至 Low 或 Info，建议作为代码质量/技术债问题处理，建议使用方括号属性访问法替换 eval 以符合现代安全编码规范

Review evidence chain:

- 扫描器规则 `dangerous-eval` 和 `javascript.browser.security.eval-detected.eval-detected` 命中了第 46 行的 eval 函数调用
- 第 46 行代码 `eval("in_obj.currentStyle."+_39)` 和 `eval("in_obj.style."+_38)` 中的变量 _39 和 _38 来源于同函数的参数 _38，而该函数在第 43 行被调用时传入的参数为硬编码字符串 'visibility'
- 项目语言分布以 Java 为主（1925），JavaScript 仅占极少部分（14），此文件为前端静态资源 domTT.js，不涉及后端逻辑且无外部可控输入源

Validation plan:

- 在浏览器中加载包含 domTT.js 的页面，在 domLib_getComputedStyle 函数入口处下断点，观察传入的 _38 参数是否始终为预期的 CSS 属性字符串（如 'visibility'）
- 使用浏览器开发者工具全局搜索 domLib_getComputedStyle 的调用点，确认是否存在任何动态拼接或来自用户输入的参数传递

Possible false-positive conditions:

- eval 仅用于替代方括号属性访问法（如 obj[prop]），属于历史遗留代码风格问题而非安全漏洞
- 传入 eval 的字符串参数完全由内部硬编码值控制，攻击者无法注入或篡改

### 2. Java Runtime.exec 可能接收外部输入

- Finding ID: `2b7372d9fdc1`
- Category: RCE
- Severity: Critical
- Confidence: Medium
- Location: `plugins/sitegraph/src/main/java/org/apache/struts2/sitegraph/SiteGraph.java:135`
- Scanner: rule-based-scanner

```text
Runtime.getRuntime().exec("dot -o" + output + "/out.gif -Tgif " + output + "/out.dot");
```

Scanner evidence: 规则 `rce-runtime-exec` 命中了高风险代码模式。

Recommendation: 避免 Runtime.exec 处理用户输入，使用 ProcessBuilder 并严格校验参数。

Evidence obligation graph:

- Decision: Rejected
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | plugins/sitegraph/src/main/java/org/apache/struts2/sitegraph/SiteGraph.java:135 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `rce-runtime-exec` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 第二轮质疑提供了完整的调用链分析，证明output变量仅来自Maven插件配置，无外部用户输入可达，且SiteGraph.render()仅在离线构建时调用，不参与Web运行时请求处理。因此，该命令注入路径不可达，属于误报。 |
| 缺少参数化、过滤、鉴权或边界校验 | Refuted | multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | plugins/sitegraph/src/main/java/org/apache/struts2/sitegraph/SiteGraph.java:135 |
| rule-based-scanner | risky_sink | Supported | low | 规则 `rce-runtime-exec` 命中了高风险代码模式。 |
| multi-agent-llm-review-agent:auditor=astron-code-latest;critic=deepseek-v4-flash;judge=deepseek-v4-pro;rounds=1 | propagation | Refuted | medium | 第二轮质疑提供了完整的调用链分析，证明output变量仅来自Maven插件配置，无外部用户输入可达，且SiteGraph.render()仅在离线构建时调用，不参与Web运行时请求处理。因此，该命令注入路径不可达，属于误报。 |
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
- Rationale: 第二轮质疑提供了完整的调用链分析，证明output变量仅来自Maven插件配置，无外部用户输入可达，且SiteGraph.render()仅在离线构建时调用，不参与Web运行时请求处理。因此，该命令注入路径不可达，属于误报。
- Risk adjustment: 风险等级应从Critical降至Info，仅作为编码规范提醒，无实际可利用漏洞

Review evidence chain:

- 第一轮判断: 代码确实使用了拼接字符串的方式调用 Runtime.exec，存在命令注入的语法风险。但变量 output 的来源尚不明确，若其仅由内部硬编码或配置文件生成则无法被外部控制，若存在外部可控的数据流则构成真实RCE漏洞，因此需要人工确认数据流向。
- 第二轮质疑: 第一轮结论高估了风险。变量output在SiteGraph类中定义且仅在构造函数中通过setOutput方法赋值，而setOutput仅在SiteGraph的构造函数中被调用，参数来自构造函数的output参数。进一步追踪发现，SiteGraph的实例化仅在离线构建工具SiteGraphPlugin的execute方法中发生，且output参数来自Maven插件配置或默认值，无任何HTTP请求或用户输入可达。因此，该命令注入路径不可达，属于误报。
- SiteGraph.render()中Runtime.exec的调用存在字符串拼接，但变量output的赋值链路完全在离线构建流程中
- SiteGraph构造函数：public SiteGraph(String output, String namespace, String views, String configDir) → this.output = output;
- SiteGraphPlugin.execute()中实例化SiteGraph：new SiteGraph(output, namespace, views, configDir)，其中output来自插件配置参数，默认值为'${project.build.directory}/sitegraph'
- 运行时画像显示入口数量为0，且无任何HTTP端点或控制器调用SiteGraph.render()
- 该插件仅在Maven构建阶段执行，不部署到Web容器中

Validation plan:

- 确认SiteGraphPlugin类仅存在于plugins/sitegraph模块中，且其execute方法仅在Maven构建生命周期中触发
- 检查项目所有Java文件中是否有任何Servlet、Filter、Action或Controller调用了SiteGraph.render()或SiteGraphPlugin.execute()，预期无
- 在安全沙箱中运行Maven构建，观察是否触发dot命令执行，确认其行为仅生成文档

Possible false-positive conditions:

- output变量完全由Maven插件配置控制，无外部用户输入
- SiteGraph类及其render方法仅在离线构建时被调用，不参与运行时请求处理
- 即使output包含恶意字符，攻击者也无法通过Web请求触发该代码路径
- output变量完全由Maven插件配置控制，无外部用户输入
- SiteGraph类及其render方法仅在离线构建时被调用，不参与运行时请求处理
- 即使output包含恶意字符，攻击者也无法通过Web请求触发该代码路径

### 3. DOCTYPE declarations are enabled for this SAXParserFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature `http://apache.org/xml/features/disallow-doctype-decl` to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features `http://xml.org/sax/features/external-general-entities` and `http://xml.org/sax/features/external-parameter-entities` to false. NOTE - The previous links are not meant to be clicked. They are the literal config key values that are supposed to be used to disable these features. For more information, see https://semgrep.dev/docs/cheat-sheets/java-xxe/#3a-documentbuilderfactory.

- Finding ID: `bfd59bb5ba20`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java:103`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Likely
- Coverage: 0.67
- Missing evidence: 存在外部可控输入或敏感数据来源; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Supported | multi-agent-llm-review-agent:fallback | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | multi-agent-llm-review-agent:fallback | 复核智能体给出误报条件和风险调整建议。 |
| 具备可复现验证或安全复核结果 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java:103 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location. |
| multi-agent-llm-review-agent:fallback | propagation | Supported | medium | 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string. |
| multi-agent-llm-review-agent:fallback | missing_guard | Supported | medium | 复核智能体给出误报条件和风险调整建议。 |
| safe-validation-generator | verification | Unknown | medium | 该类型暂无自动验证模板，已生成手工验证模板。 |

Cost-aware verification path:

| Iteration | Action | Target | Cost | Coverage | Reward | Detail |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | llm_multi_round | propagation | high | 0.33 → 0.67 | 0.3400 | 三轮 LLM 复核(auditor→critic→judge)验证传播路径 |
| 2 | ast_analysis | controllable_source | low | 0.67 → 0.67 | 0.0000 | AST 数据流分析追踪 Source 到 Sink 路径 |
| 3 | safe_validation | verification | low | 0.67 → 0.67 | 0.0000 | 生成安全验证工件 |

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

Review conclusion:

- Reviewer: multi-agent-llm-review-agent:fallback
- Verdict: likely_true_positive
- Confidence: Medium
- Rationale: 多轮 LLM 复核未完成，保留第一轮结论。失败原因：LLM JSON field `risk_adjustment` must be a non-empty string.
- Risk adjustment: 维持High。Struts2历史上多次出现XXE相关高危漏洞，且该缺陷位于核心XML解析工具类中，影响范围广，若被触发可导致任意文件读取或SSRF。

Review evidence chain:

- 代码第95行：factory = SAXParserFactory.newInstance()，未调用setFeature设置XXE防护属性
- 代码第98行：factory.setValidating(true)开启了DTD验证，进一步增加了处理外部实体的风险
- 代码第103行：parser = factory.newSAXParser()，使用不安全的工厂实例化解析器

Validation plan:

- 编写单元测试，构造包含外部实体引用的恶意XML字符串（如<!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>），调用DomHelper.parse方法并传入该输入流，观察是否成功解析且未抛出XXE相关异常
- 在测试环境中使用简易HTTP服务器监控，恶意XML指向该HTTP服务器的URL，调用DomHelper.parse后检查HTTP服务器是否收到来自解析器的出站请求（DNS或HTTP交互）

Possible false-positive conditions:

- 如果所有调用DomHelper.parse的上层方法在传入前已对输入流进行了安全过滤或预处理（剥离了DOCTYPE声明），则该漏洞在实际场景中不可利用
- 如果JVM底层默认配置或全局安全策略已禁用了外部实体解析，则该缺陷无法被触发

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

- 候选风险位于 `core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java:103`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-112026/targets/apache-struts/validation/bfd59bb5ba20_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 4. DOCTYPE declarations are enabled for this SAXParserFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature `http://apache.org/xml/features/disallow-doctype-decl` to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features `http://xml.org/sax/features/external-general-entities` and `http://xml.org/sax/features/external-parameter-entities` to false. NOTE - The previous links are not meant to be clicked. They are the literal config key values that are supposed to be used to disable these features. For more information, see https://semgrep.dev/docs/cheat-sheets/java-xxe/#3a-documentbuilderfactory.

- Finding ID: `666149ddf958`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java:1415`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java:1415 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-827: The product does not restrict a reference to a Document Type Definition (DTD) to the intended control sphere. This might allow attackers to reference arbitrary DTDs, possibly causing the product to ex |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java:1415 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-611: The product processes an XML document that can contain XML entities with URIs that resolve to documents outside of the intended sphere of control, causing the product to embed incorrect documents into |
| knowledge-base-agent | missing_guard | Supported | low | CWE-776: The product uses XML documents and allows their structure to be defined with a Document Type Definition (DTD), but it does not properly control the number of recursive definitions of entities.  If the |
| knowledge-base-agent | missing_guard | Supported | low | CWE-827: The product does not restrict a reference to a Document Type Definition (DTD) to the intended control sphere. This might allow attackers to reference arbitrary DTDs, possibly causing the product to ex |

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

- 扫描器 `semgrep` 在 `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java:1415` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 5. DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false.

- Finding ID: `6bada9dcb744`
- Category: CWE-611: Improper Restriction of XML External Entity Reference
- Severity: High
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java:94`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-24: The product uses external input to construct a pathname that should be within a restricted directory, but it does not properly neutralize "../" sequences that can resolve to a location that is outside |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java:94 |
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

- 扫描器 `semgrep` 在 `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java:94` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 6. 安全场景使用不安全随机数生成器

- Finding ID: `4f1b6be38903`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `apps/showcase/src/main/java/org/apache/struts2/showcase/hangman/PropertiesVocabSource.java:55`
- Scanner: rule-based-scanner

```text
long vocabIndex = Math.round((Math.random() * (double) prop.size()));
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/showcase/src/main/java/org/apache/struts2/showcase/hangman/PropertiesVocabSource.java:55 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | safe-validation-generator | 该类型暂无自动验证模板，已生成手工验证模板。 |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | apps/showcase/src/main/java/org/apache/struts2/showcase/hangman/PropertiesVocabSource.java:55 |
| rule-based-scanner | weak_generator | Supported | low | 规则 `insecure-random` 命中了高风险代码模式。 |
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

- 候选风险位于 `apps/showcase/src/main/java/org/apache/struts2/showcase/hangman/PropertiesVocabSource.java:55`。

Generated artifacts:

- `E:/Code/semester6/AgentAudit/1/AgentAudit/experiments/results/llm-20/20260716-112026/targets/apache-struts/validation/4f1b6be38903_manual_validation.md`

Limitations:

- 需要人工或 LLM 进一步分析调用链。

### 7. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `89063aef5fc8`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/ActionSupport.java:124`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/ActionSupport.java:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | heuristic-review-agent | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| 缺少参数化、过滤、鉴权或边界校验 | Supported | knowledge-base-agent | CWE-154: ach argument in quotes after the escaping/filtering step. Be careful of argument injection (CWE-88). Inputs should be decoded and canonicalized to the application's current internal representation bef |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/ActionSupport.java:124 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| heuristic-review-agent | propagation | Unknown | medium | 当前复核器无法仅凭规则类型判断是否真实可利用，需要人工或 LLM 深入分析。 |
| heuristic-review-agent | missing_guard | Unknown | medium | 复核智能体给出误报条件和风险调整建议。 |
| knowledge-base-agent | missing_guard | Supported | low | CWE-163: ach argument in quotes after the escaping/filtering step. Be careful of argument injection (CWE-88). Inputs should be decoded and canonicalized to the application's current internal representation bef |
| knowledge-base-agent | missing_guard | Supported | low | CWE-161: ach argument in quotes after the escaping/filtering step. Be careful of argument injection (CWE-88). Inputs should be decoded and canonicalized to the application's current internal representation bef |
| knowledge-base-agent | missing_guard | Supported | low | CWE-154: ach argument in quotes after the escaping/filtering step. Be careful of argument injection (CWE-88). Inputs should be decoded and canonicalized to the application's current internal representation bef |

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

- 扫描器 `semgrep` 在 `core/src/main/java/com/opensymphony/xwork2/ActionSupport.java:124` 报告候选风险。
- 需要结合调用链、输入来源和运行环境继续判断。

Validation plan:

- 读取上下文代码，识别数据来源、传播路径和危险 sink。
- 确认是否存在校验、编码、鉴权或沙箱边界。
- 生成最小无害复现步骤并记录结果。

Possible false-positive conditions:

- 缺少调用链和输入来源时，不应直接判定为真实漏洞。

### 8. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `ae9e3a039d7c`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkBasicConverter.java:168`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkBasicConverter.java:168 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkBasicConverter.java:168 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 9. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `4d8700b3e13e`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkConverter.java:196`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkConverter.java:196 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/conversion/impl/XWorkConverter.java:196 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 10. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `75c16b1394e1`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/interceptor/AliasInterceptor.java:124`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/interceptor/AliasInterceptor.java:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/interceptor/AliasInterceptor.java:124 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 11. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `4e543243132b`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/interceptor/ParametersInterceptor.java:160`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/interceptor/ParametersInterceptor.java:160 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/interceptor/ParametersInterceptor.java:160 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 12. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `b3879cd2e30c`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/interceptor/StaticParametersInterceptor.java:125`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/interceptor/StaticParametersInterceptor.java:125 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/interceptor/StaticParametersInterceptor.java:125 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 13. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `dbf821ad1b26`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlUtil.java:96`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlUtil.java:96 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlUtil.java:96 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 14. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `4ddbf7efbd08`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:80`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:80 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 15. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `90f751a1f8dd`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:94`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:94 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 16. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `01f6c6f6a4b7`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:102`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:102 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/ognl/OgnlValueStackFactory.java:102 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 17. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `f65481dfad42`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/spring/SpringProxyableObjectFactory.java:53`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/spring/SpringProxyableObjectFactory.java:53 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/spring/SpringProxyableObjectFactory.java:53 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 18. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `444662d86bad`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/ClassLoaderUtil.java:171`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/ClassLoaderUtil.java:171 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/ClassLoaderUtil.java:171 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 19. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `feb46be3d3b5`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/LocalizedTextUtil.java:448`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/LocalizedTextUtil.java:448 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/LocalizedTextUtil.java:448 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 20. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `0707a03d4541`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java:152`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java:152 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java:152 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 21. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `2b7fe3ca7149`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java:195`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java:195 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/TextParseUtil.java:195 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 22. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `a0b9948ebea8`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java:90`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java:90 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java:90 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 23. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `6cbbcd43e7ca`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java:123`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java:123 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/com/opensymphony/xwork2/util/logging/LoggerFactory.java:123 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 24. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `d497ba9ddf3a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/components/ServletUrlRenderer.java:68`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/components/ServletUrlRenderer.java:68 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/components/ServletUrlRenderer.java:68 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 25. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `bba565673ce9`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/components/Set.java:94`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/components/Set.java:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/components/Set.java:94 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 26. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `55ab98a20d66`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java:346`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java:346 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java:346 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 27. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `0a270c88fa60`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java:355`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java:355 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/dispatcher/Dispatcher.java:355 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 28. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `017408204dc3`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/dispatcher/StrutsRequestWrapper.java:72`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/dispatcher/StrutsRequestWrapper.java:72 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/dispatcher/StrutsRequestWrapper.java:72 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 29. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `565873491d29`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/CookieInterceptor.java:326`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/CookieInterceptor.java:326 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/CookieInterceptor.java:326 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 30. A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);'

- Finding ID: `39acc8c75035`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java:92`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java:92 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java:92 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 31. A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);'

- Finding ID: `990c5fc58fa3`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java:92`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java:92 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/CookieProviderInterceptor.java:92 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 32. A cookie was detected without setting the 'HttpOnly' flag. The 'HttpOnly' flag for cookies instructs the browser to forbid client-side scripts from reading the cookie. Set the 'HttpOnly' flag by calling 'cookie.setHttpOnly(true);'

- Finding ID: `2e8bf296fe10`
- Category: CWE-1004: Sensitive Cookie Without 'HttpOnly' Flag
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:350`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:350 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:350 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-httponly.cookie-missing-httponly` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 33. A cookie was detected without setting the 'secure' flag. The 'secure' flag for cookies prevents the client from transmitting the cookie over insecure channels such as HTTP. Set the 'secure' flag by calling 'cookie.setSecure(true);'

- Finding ID: `441cda8efeab`
- Category: CWE-614: Sensitive Cookie in HTTPS Session Without 'Secure' Attribute
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:350`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:350 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:350 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.cookie-missing-secure-flag.cookie-missing-secure-flag` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 34. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `d9126c536e32`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/MessageStorePreResultListener.java:104`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/MessageStorePreResultListener.java:104 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/MessageStorePreResultListener.java:104 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 35. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `60f2aa639de7`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java:275`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java:275 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java:275 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 36. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `0bfdab5b21ba`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java:333`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java:333 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/ScopeInterceptor.java:333 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 37. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `707acb9fe2a5`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java:144`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java:144 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 38. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `16791cfb61cb`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java:213`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java:213 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/debugging/DebuggingInterceptor.java:213 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 39. Application redirects to a destination URL specified by a user-supplied parameter that is not validated. This could direct users to malicious locations. Consider using an allowlist to validate URLs.

- Finding ID: `d0ef7f5b6e51`
- Category: CWE-601: URL Redirection to Untrusted Site ('Open Redirect')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java:255`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.unvalidated-redirect.unvalidated-redirect` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 重定向目标来自外部输入; 缺少目标白名单校验; 验证重定向是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java:255 |
| 存在重定向函数调用 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unvalidated-redirect.unvalidated-redirect` matched this code location. |
| 重定向目标来自外部输入 | Unknown | - | - |
| 缺少目标白名单校验 | Unknown | - | - |
| 验证重定向是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java:255 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unvalidated-redirect.unvalidated-redirect` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 40. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `39013eff77bf`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/util/StrutsUtil.java:127`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/util/StrutsUtil.java:127 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/util/StrutsUtil.java:127 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 41. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `4795d540af9f`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/util/TextProviderHelper.java:69`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/util/TextProviderHelper.java:69 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/util/TextProviderHelper.java:69 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 42. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `ccf36b462482`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/views/xslt/XSLTResult.java:149`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/views/xslt/XSLTResult.java:149 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/views/xslt/XSLTResult.java:149 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 43. This tag is missing an 'integrity' subresource integrity attribute. The 'integrity' attribute allows for the browser to verify that externally hosted files (for example from a CDN) are delivered without unexpected manipulation. Without this attribute, if an attacker can modify the externally hosted resource, this could lead to XSS and other types of attacks. To prevent this, include the base64-encoded cryptographic hash of the resource (file) you’re telling the browser to fetch in the 'integrity' attribute for all externally hosted files.

- Finding ID: `109bafbc2b12`
- Category: CWE-353: Missing Support for Integrity Check
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/resources/org/apache/struts2/interceptor/debugging/webconsole.html:27`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/resources/org/apache/struts2/interceptor/debugging/webconsole.html:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/resources/org/apache/struts2/interceptor/debugging/webconsole.html:27 |
| semgrep | risky_sink | Supported | low | Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 44. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `cfc3dee2d924`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/JSPLoader.java:99`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/JSPLoader.java:99 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/JSPLoader.java:99 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 45. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `87c44f07a49c`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java:62`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java:62 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java:62 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 46. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `6f07ca2ced8d`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java:65`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java:65 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/el/util/ReflectionUtil.java:65 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 47. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `d8ce8378f58b`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/JspCompilationContext.java:225`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/JspCompilationContext.java:225 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/JspCompilationContext.java:225 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 48. An expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `4b77772b950b`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Node.java:2135`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Node.java:2135 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Node.java:2135 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 49. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `198c68fc690f`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/TagPluginManager.java:107`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/TagPluginManager.java:107 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/TagPluginManager.java:107 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 50. An expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `4b7d500cfe41`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Validator.java:1511`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Validator.java:1511 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/Validator.java:1511 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 51. An expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `230e70a667ff`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/PageContextImpl.java:910`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/PageContextImpl.java:910 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/PageContextImpl.java:910 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.el-injection.el-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 52. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `4b331f047eb2`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/TagHandlerPool.java:53`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/TagHandlerPool.java:53 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/runtime/TagHandlerPool.java:53 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 53. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `65d0c16ba20b`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/gxp/src/main/java/org/apache/struts2/views/gxp/AbstractGxp.java:168`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/gxp/src/main/java/org/apache/struts2/views/gxp/AbstractGxp.java:168 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/gxp/src/main/java/org/apache/struts2/views/gxp/AbstractGxp.java:168 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 54. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `6d59121ec1dd`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/jasperreports/src/main/java/org/apache/struts2/views/jasperreports/JasperReportsResult.java:244`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/jasperreports/src/main/java/org/apache/struts2/views/jasperreports/JasperReportsResult.java:244 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/jasperreports/src/main/java/org/apache/struts2/views/jasperreports/JasperReportsResult.java:244 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 55. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `f679855a2935`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java:80`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java:80 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java:80 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 56. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `690e2ed6bfd0`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java:89`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java:89 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/AbstractTagHandler.java:89 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 57. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `15aa9d4bd196`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/SelectHandler.java:119`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/SelectHandler.java:119 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/javatemplates/src/main/java/org/apache/struts2/views/java/simple/SelectHandler.java:119 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 58. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `313418d76057`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/json/src/main/java/org/apache/struts2/json/JSONInterceptor.java:76`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/json/src/main/java/org/apache/struts2/json/JSONInterceptor.java:76 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/json/src/main/java/org/apache/struts2/json/JSONInterceptor.java:76 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 59. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `8d8d874991af`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/json/src/main/java/org/apache/struts2/json/JSONResult.java:210`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/json/src/main/java/org/apache/struts2/json/JSONResult.java:210 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/json/src/main/java/org/apache/struts2/json/JSONResult.java:210 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 60. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `def35d1ccf8d`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java:325`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java:325 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java:325 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 61. If an attacker can supply values that the application then uses to determine which class to instantiate or which method to invoke, the potential exists for the attacker to create control flow paths through the application that were not intended by the application developers. This attack vector may allow the attacker to bypass authentication or access control checks or otherwise cause the application to behave in an unexpected manner.

- Finding ID: `e5c8af675465`
- Category: CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java:335`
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
| 定位到具体文件与代码行 | Supported | semgrep | plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java:335 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/json/src/main/java/org/apache/struts2/json/JSONWriter.java:335 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.unsafe-reflection.unsafe-reflection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 62. A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation.

- Finding ID: `b2050b7728fa`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: Medium
- Confidence: Medium
- Location: `plugins/tiles/src/main/java/org/apache/struts2/tiles/StrutsAttributeEvaluator.java:40`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/tiles/src/main/java/org/apache/struts2/tiles/StrutsAttributeEvaluator.java:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | plugins/tiles/src/main/java/org/apache/struts2/tiles/StrutsAttributeEvaluator.java:40 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 63. Default session middleware settings: `setSecure` not set to true. This ensures that the cookie is sent only over HTTPS to prevent cross-site scripting attacks.

- Finding ID: `f405fc06dc9e`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:348`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:348 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.servlets.security.cookie-issecure-false.cookie-issecure-false` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/interceptor/I18nInterceptor.java:348 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.servlets.security.cookie-issecure-false.cookie-issecure-false` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 64. URL rewriting has significant security risks. Since session ID appears in the URL, it may be easily seen by third parties.

- Finding ID: `8538afa11aac`
- Category: CWE-200: Exposure of Sensitive Information to an Unauthorized Actor
- Severity: Medium
- Confidence: Medium
- Location: `core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java:177`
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
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java:177 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| semgrep | location | Supported | low | core/src/main/java/org/apache/struts2/result/ServletRedirectResult.java:177 |
| semgrep | risky_sink | Supported | low | Semgrep rule `java.lang.security.audit.url-rewriting.url-rewriting` matched this code location. |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 65. 整数运算可能溢出

- Finding ID: `97ab7edcc52d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java:103`
- Scanner: rule-based-scanner

```text
int upperNibble = getDec(inputChars[2*i]);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java:103 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 66. 整数运算可能溢出

- Finding ID: `fffd2859f329`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java:104`
- Scanner: rule-based-scanner

```text
int lowerNibble =  getDec(inputChars[2*i + 1]);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java:104 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | core/src/main/java/org/apache/struts2/util/tomcat/buf/HexUtils.java:104 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 67. 整数运算可能溢出

- Finding ID: `2a19b361a041`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/Constants.java:81`
- Scanner: rule-based-scanner

```text
public static final int DEFAULT_BUFFER_SIZE = 8 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/Constants.java:81 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/Constants.java:81 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 68. 整数运算可能溢出

- Finding ID: `d926462d4c50`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/PageInfo.java:58`
- Scanner: rule-based-scanner

```text
private int buffer = 8*1024;    // XXX confirm
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/PageInfo.java:58 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/PageInfo.java:58 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 69. 整数运算可能溢出

- Finding ID: `4b0ae0cb3a72`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java:145`
- Scanner: rule-based-scanner

```text
int newLength = this.ch.length * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java:145 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java:145 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.

### 70. 整数运算可能溢出

- Finding ID: `689801e9f778`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java:164`
- Scanner: rule-based-scanner

```text
int newLength = this.ch.length * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java:164 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

Tool / Agent evidence chain:

| Producer | Node | Status | Cost | Evidence |
| --- | --- | --- | --- | --- |
| rule-based-scanner | location | Supported | low | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/XMLStringBuffer.java:164 |
| rule-based-scanner | arithmetic_operation | Supported | low | 规则 `integer-overflow` 命中了高风险代码模式。 |

Cost-aware verification path:

- No iteration was required or enabled for this candidate.

Finite-depth search (Beam / MCTS):

- Not triggered; finite-depth search is reserved for complex high-risk candidates.
