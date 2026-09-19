# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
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
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 93
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 93
- Evidence ledger entries: 186

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 97 | 22.55s | Rule scanner completed with 97 finding(s). | experiments\results\historical-20\20260716-final\targets\spring-framework\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 46 | 70.92s | Semgrep completed with 46 finding(s). | experiments\results\historical-20\20260716-final\targets\spring-framework\tool-execution\semgrep-execution.json |
| gitleaks | completed | 3 | 2.46s | Gitleaks completed with 3 finding(s). | experiments\results\historical-20\20260716-final\targets\spring-framework\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Insecure Deserialization | `spring-context/src/testFixtures/java/org/springframework/context/testfixture/AbstractApplicationContextTests.java` | 167 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `spring-core/src/main/java/org/springframework/util/SerializationUtils.java` | 66 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java` | 64 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java` | 78 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| High | review | CWE-502: Deserialization of Untrusted Data | `spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java` | 37 | Using an arbitrary object ('RemoteInvocation invocation') with Java RMI is an insecure deserialization vulnerability. This object can be manipulated by a malicious actor allowing them to execute code on your system. Instead, use an integer ID to look up your object, or consider alternative serialization schemes such as JSON. | Needs Verification | 0.33 |
| High | review | CWE-611: Improper Restriction of XML External Entity Reference | `spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java` | 162 | DOCTYPE declarations are enabled for this DocumentBuilderFactory. This is vulnerable to XML external entity attacks. Disable this by setting the feature "http://apache.org/xml/features/disallow-doctype-decl" to true. Alternatively, allow DOCTYPE declarations and only prohibit external entities declarations. This can be done by setting the features "http://xml.org/sax/features/external-general-entities" and "http://xml.org/sax/features/external-parameter-entities" to false. | Needs Verification | 0.33 |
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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-context/src/testFixtures/java/org/springframework/context/testfixture/AbstractApplicationContextTests.java:167 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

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
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:64 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-core/src/testFixtures/java/org/springframework/core/testfixture/io/SerializationTestUtils.java:78 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `java.lang.security.audit.object-deserialization.object-deserialization` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | spring-context/src/main/java/org/springframework/remoting/rmi/RmiInvocationHandler.java:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `java.rmi.security.server-dangerous-object-deserialization.server-dangerous-object-deserialization` matched this code location. \| semgrep: Semgrep rule `java.rmi.security.server-dangerous-class-deserialization.server-dangerous-class-deserialization` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | spring-orm/src/main/java/org/springframework/orm/jpa/persistenceunit/PersistenceUnitReader.java:162 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `java.lang.security.audit.xxe.documentbuilderfactory-disallow-doctype-decl-missing.documentbuilderfactory-disallow-doctype-decl-missing` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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
