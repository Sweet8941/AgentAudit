# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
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
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 174
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 174
- Evidence ledger entries: 358

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 42 | 5.68s | Rule scanner completed with 42 finding(s). | experiments\results\historical-20\20260716-final\targets\gitea\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 199 | 63.80s | Semgrep completed with 199 finding(s). | experiments\results\historical-20\20260716-final\targets\gitea\tool-execution\semgrep-execution.json |
| gitleaks | completed | 58 | 1.95s | Gitleaks completed with 58 finding(s). | experiments\results\historical-20\20260716-final\targets\gitea\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `contrib/pr/checkout.go` | 72 | 疑似泄露密钥：Uncovered a JSON Web Token, which may lead to unauthorized access to web applications and sensitive user data. | Needs Review | 0.60 |
| High | review | CWE-269: Improper Privilege Management | `Dockerfile` | 61 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-250: Execution with Unnecessary Privileges | `Dockerfile` | 62 | By not specifying a USER, a program in the container may run as 'root'. This is a security hazard. If an attacker can control a process running as root, they may have control over the container. Ensure that the last USER in a Dockerfile is a USER other than 'root'. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/serv.go` | 303 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `cmd/serv.go` | 308 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `contrib/pr/checkout.go` | 258 | Detected non-static command inside Command. Audit the input to 'exec.Command'. If unverified user data can reach this call site, this is a code injection vulnerability. A malicious actor can inject a malicious script to execute arbitrary code. | Needs Review | 0.50 |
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
| 生成本地复核清单 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | Dockerfile:61 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `dockerfile.security.missing-user-entrypoint.missing-user-entrypoint` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/serv.go:303 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | cmd/serv.go:308 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | contrib/pr/checkout.go:258 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `go.lang.security.audit.dangerous-exec-command.dangerous-exec-command` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：os.Args(os.Args)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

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
