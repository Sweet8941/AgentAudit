# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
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
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 70
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 70
- Evidence ledger entries: 140

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 23 | 4.85s | Rule scanner completed with 23 finding(s). | experiments\results\historical-20\20260716-final\targets\apache-struts\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 67 | 40.76s | Semgrep completed with 67 finding(s). | experiments\results\historical-20\20260716-final\targets\apache-struts\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 1.00s | Gitleaks completed with 0 finding(s). | experiments\results\historical-20\20260716-final\targets\apache-struts\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| High | priority | Unsafe Evaluation | `core/src/main/resources/org/apache/struts2/static/domTT.js` | 46 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Critical | review | RCE | `plugins/sitegraph/src/main/java/org/apache/struts2/sitegraph/SiteGraph.java` | 135 | Java Runtime.exec 可能接收外部输入 | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java` | 103 | DOCTYPE declarations are enabled for this SAXParserFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature `http://apache.org/xml/features/disallow-doctype-decl` to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features `http://xml.org/sax/features/external-general-entities` and `http://xml.org/sax/features/external-parameter-entities` to false. NOTE - The previous links are not meant to be clicked. They are the literal config key values that are supposed to be used to disable these features. For more information, see https://semgrep.dev/docs/cheat-sheets/java-xxe/#3a-documentbuilderfactory. | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java` | 1415 | DOCTYPE declarations are enabled for this SAXParserFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature `http://apache.org/xml/features/disallow-doctype-decl` to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features `http://xml.org/sax/features/external-general-entities` and `http://xml.org/sax/features/external-parameter-entities` to false. NOTE - The previous links are not meant to be clicked. They are the literal config key values that are supposed to be used to disable these features. For more information, see https://semgrep.dev/docs/cheat-sheets/java-xxe/#3a-documentbuilderfactory. | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java` | 94 | DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false. | Needs Verification | 0.33 |
| Medium | context | Insecure Random | `apps/showcase/src/main/java/org/apache/struts2/showcase/hangman/PropertiesVocabSource.java` | 55 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-94: Improper Control of Generation of Code ('Code Injection') | `core/src/main/java/com/opensymphony/xwork2/ActionSupport.java` | 124 | A expression is built with a dynamic value. The source of the value(s) should be verified to avoid that unfiltered values fall into this risky code evaluation. | Candidate | 0.33 |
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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | core/src/main/resources/org/apache/struts2/static/domTT.js:46 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | rule-based-scanner: 规则 `dangerous-eval` 命中了高风险代码模式。 \| semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. \| semgrep: Semgrep rule `javascript.browser.security.eval-detected.eval-detected` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | plugins/sitegraph/src/main/java/org/apache/struts2/sitegraph/SiteGraph.java:135 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `rce-runtime-exec` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/util/DomHelper.java:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/compiler/JspDocumentParser.java:1415 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.saxparserfactory-disallow-doctype-decl-missing.saxparserfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | plugins/embeddedjsp/src/main/java/org/apache/struts2/jasper/xmlparser/ParserUtils.java:94 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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
| 验证弱随机数是否可利用 | Unknown | - | - |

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

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | core/src/main/java/com/opensymphony/xwork2/ActionSupport.java:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.ognl-injection.ognl-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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
