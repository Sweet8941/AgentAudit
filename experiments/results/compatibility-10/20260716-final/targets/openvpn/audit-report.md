# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\openvpn-master`
- Source files: 333
- Languages: C(158), C/C++(143), Python(7), Shell(25)
- Frameworks: None detected
- Dependency files: None found
- Entry points: 4
- Symbols indexed: 25
- Data-flow facts: 905

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 194
- Critical / High: 39
- Priority triage: 2
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 194
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 194
- Evidence ledger entries: 605

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 212 | 2.07s | Rule scanner completed with 212 finding(s). | experiments\results\compatibility-10\20260716-final\targets\openvpn\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 21 | 16.12s | Semgrep completed with 21 finding(s). | experiments\results\compatibility-10\20260716-final\targets\openvpn\tool-execution\semgrep-execution.json |
| gitleaks | completed | 17 | 0.61s | Gitleaks completed with 17 finding(s). | experiments\results\compatibility-10\20260716-final\targets\openvpn\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch` | 491 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `src/openvpn/pkcs11_openssl.c` | 68 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/test-ssllib.yml` | 88 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/test-ssllib.yml` | 92 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/test-ssllib.yml` | 96 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/test-ssllib.yml` | 105 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/test-ssllib.yml` | 111 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | SSRF | `dev-tools/gerrit-send-mail.py` | 34 | 服务端请求 URL 可能由外部输入控制 | Needs Review | 0.50 |
| High | review | Buffer Overflow | `src/openvpn/auth_token.c` | 355 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Secret Exposure | `src/openvpn/crypto.c` | 1923 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Buffer Overflow | `src/openvpn/crypto_openssl.c` | 726 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/env_set.c` | 334 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/init.c` | 782 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/init.c` | 1607 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/manage.c` | 2080 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/manage.c` | 2396 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/misc.c` | 248 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/networking_sitnl.c` | 217 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/networking_sitnl.c` | 219 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/options_parse.c` | 249 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/ps.c` | 342 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/push_util.c` | 86 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/route.c` | 3099 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/route.c` | 3119 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 423 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 445 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 1042 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socket.c` | 3101 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/socks.c` | 327 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Secret Exposure | `src/openvpn/ssl_openssl.c` | 609 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Buffer Overflow | `src/openvpn/status.c` | 237 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/tun.c` | 3021 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/win32.c` | 913 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/win32.c` | 926 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpn/win32.c` | 971 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpnserv/interactive.c` | 2095 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/openvpnserv/interactive.c` | 2769 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/plugins/auth-pam/auth-pam.c` | 347 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `src/plugins/auth-pam/utils.c` | 82 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `renovate.json` | 4 | This Renovate configuration does not set a minimum release age. Newly published packages can be malicious or unstable. Add `"minimumReleaseAge": "7 days"` within a `packageRules` entry to wait 7 days before proposing updates to newly published package versions. Set `"minimumReleaseAge": false` to set an exception for minimal release age for the package rule. Added in: v42 | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/options_util.c` | 51 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/options_util.c` | 84 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 103 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 177 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 211 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_ncp.c` | 218 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Candidate | 0.33 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_verify.c` | 871 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | CWE-676: Use of Potentially Dangerous Function | `src/openvpn/ssl_verify.c` | 881 | Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead. | Needs Review | 0.50 |
| Medium | context | Integer Overflow | `src/openvpn/base64.c` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/buffer.h` | 1152 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/buffer.h` | 1153 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/console_builtin.c` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto.c` | 1560 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto_epoch.c` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto_mbedtls_legacy.c` | 698 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/crypto_mbedtls_legacy.c` | 713 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/cryptoapi.c` | 365 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/cryptoapi.c` | 408 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dco_linux.c` | 344 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 98 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 110 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 135 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/dhcp.c` | 216 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/env_set.c` | 332 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 209 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 597 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 598 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/error.c` | 599 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/event.c` | 913 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/event.c` | 914 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/forward.c` | 861 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/forward.c` | 1432 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/init.c` | 426 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/init.c` | 1491 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 363 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 939 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 1280 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 1411 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.c` | 3011 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/manage.h` | 241 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.c` | 328 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.h` | 133 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.h` | 134 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/mroute.h` | 135 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 140 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 146 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/multi.h` | 188 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/networking_sitnl.c` | 463 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/occ.h` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/occ.h` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 299 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 307 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 308 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 309 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 310 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 311 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/openvpn.h` | 454 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.c` | 2056 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.c` | 4807 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 127 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 128 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 129 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 134 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 136 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 139 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 141 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 144 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 150 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 324 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 340 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 346 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 348 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 349 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 355 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 365 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 470 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 495 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 521 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 616 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options.h` | 623 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/options_util.c` | 234 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/otime.h` | 124 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/packet_id.h` | 119 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/pkcs11_openssl.c` | 175 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/pkcs11_openssl.c` | 250 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/platform.c` | 547 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/plugin.c` | 341 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/pool.c` | 614 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/push.c` | 810 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/reliable.h` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.c` | 3861 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.c` | 3892 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 113 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 136 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 184 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 223 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 238 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 245 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 247 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 254 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/route.h` | 403 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/run_command.c` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/schedule.h` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/shaper.h` | 159 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/sig.c` | 389 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.c` | 950 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.h` | 95 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket.h` | 207 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/socket_util.c` | 602 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 71 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 73 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 74 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 2192 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl.c` | 2648 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 233 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 503 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 637 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_common.h` | 638 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_openssl.c` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_openssl.c` | 2046 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_openssl.h` | 59 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_verify_mbedtls.c` | 222 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/ssl_verify_mbedtls.c` | 360 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.c` | 205 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 159 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 183 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 186 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/tun.h` | 237 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/win32.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/win32.c` | 63 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/xkey_common.h` | 166 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpn/xkey_helper.c` | 73 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/msica_arg.c` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/msica_arg.c` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/msica_arg.c` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnmsica/openvpnmsica.c` | 1019 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1017 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1043 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 1402 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/interactive.c` | 2287 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/openvpnserv/validate.c` | 263 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/plugins/auth-pam/auth-pam.c` | 431 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/plugins/auth-pam/auth-pam.c` | 690 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/plugins/auth-pam/utils.c` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tapctl/error.c` | 25 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tapctl/tap.c` | 1178 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `src/tapctl/tap.c` | 1179 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `f62fd258440e`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch:491`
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
| 定位到具体文件与代码行 | Supported | gitleaks | contrib/vcpkg-ports/pkcs11-helper/pkcs11-helper-001-RFC7512.patch:491 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 2. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `6ab451d0f16f`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `src/openvpn/pkcs11_openssl.c:68`
- Scanner: gitleaks

```text
XKEY_SIGALG sigalg, REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | src/openvpn/pkcs11_openssl.c:68 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 3. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `cdee5f37e25e`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/test-ssllib.yml:88`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test-ssllib.yml:88 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 4. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `bf47d5c30145`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/test-ssllib.yml:92`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test-ssllib.yml:92 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 5. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `8ea21e535946`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/test-ssllib.yml:96`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test-ssllib.yml:96 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 6. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `561987b18876`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/test-ssllib.yml:105`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test-ssllib.yml:105 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 7. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `0d0f7151f0db`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/test-ssllib.yml:111`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/test-ssllib.yml:111 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 8. 服务端请求 URL 可能由外部输入控制

- Finding ID: `32720e79be6d`
- Category: SSRF
- Severity: High
- Confidence: Medium
- Location: `dev-tools/gerrit-send-mail.py:34`
- Scanner: rule-based-scanner

```text
r = requests.get(f"{args.url}/changes/{args.changeid}", params=params)
```

Scanner evidence: 规则 `ssrf-url-fetch` 命中了高风险代码模式。

Recommendation: 对请求 URL 做白名单校验，禁止访问内网地址和云元数据服务。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 传播路径可解释; 缺少 URL 白名单或内网地址过滤; 验证 SSRF 是否可触发

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | dev-tools/gerrit-send-mail.py:34 |
| 存在 HTTP 请求或 URL 获取操作 | Supported | rule-based-scanner | 规则 `ssrf-url-fetch` 命中了高风险代码模式。 |
| URL 来源可由外部输入控制 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：args(function_parameter), details(function_parameter)。 |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少 URL 白名单或内网地址过滤 | Unknown | - | - |
| 验证 SSRF 是否可触发 | Unknown | - | - |

### 9. C/C++ 不安全内存操作函数

- Finding ID: `022b0cc2a819`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/auth_token.c:355`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/auth_token.c:355 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 10. 疑似硬编码密钥或口令

- Finding ID: `056602532be1`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/crypto.c:1923`
- Scanner: rule-based-scanner

```text
const char *secret = "tls1-prf-test-secret";
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto.c:1923 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 11. C/C++ 不安全内存操作函数

- Finding ID: `9ddfea2b45de`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/crypto_openssl.c:726`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_openssl.c:726 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 12. C/C++ 不安全内存操作函数

- Finding ID: `85c63ea5395e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/env_set.c:334`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/env_set.c:334 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 13. C/C++ 不安全内存操作函数

- Finding ID: `3abeae626974`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/init.c:782`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:782 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 14. C/C++ 不安全内存操作函数

- Finding ID: `b64e96dcf92f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/init.c:1607`
- Scanner: rule-based-scanner

```text
getsockname(c->c2.link_sockets[0]->sd, &local.addr.sa, &sa_len);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:1607 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 15. C/C++ 不安全内存操作函数

- Finding ID: `34222124a4e6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/manage.c:2080`
- Scanner: rule-based-scanner

```text
if (!getsockname(man->connection.sd_top, (struct sockaddr *)&addr, &addrlen))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:2080 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 16. C/C++ 不安全内存操作函数

- Finding ID: `1a9a1a2293cb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/manage.c:2396`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:2396 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 17. C/C++ 不安全内存操作函数

- Finding ID: `e8dad680f45a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/misc.c:248`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/misc.c:248 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 18. C/C++ 不安全内存操作函数

- Finding ID: `a0df6d813dd8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/networking_sitnl.c:217`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_sitnl.c:217 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 19. C/C++ 不安全内存操作函数

- Finding ID: `0b3b9cf98c30`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/networking_sitnl.c:219`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_sitnl.c:219 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 20. C/C++ 不安全内存操作函数

- Finding ID: `4d0b3aaebfad`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/options_parse.c:249`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options_parse.c:249 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 21. C/C++ 不安全内存操作函数

- Finding ID: `1351ab0416e2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ps.c:342`
- Scanner: rule-based-scanner

```text
&& !getsockname(cp->sd, (struct sockaddr *)&to.addr.sa, &dlen))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ps.c:342 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 22. C/C++ 不安全内存操作函数

- Finding ID: `ee20a9422f6a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/push_util.c:86`
- Scanner: rule-based-scanner

```text
strcpy(ret, src);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/push_util.c:86 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 23. C/C++ 不安全内存操作函数

- Finding ID: `e758a3ec9785`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/route.c:3099`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3099 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 24. C/C++ 不安全内存操作函数

- Finding ID: `361b747fbfb7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/route.c:3119`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3119 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 25. C/C++ 不安全内存操作函数

- Finding ID: `65f0fbdd140c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:423`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_SNDBUF, (void *)&val, &len) == 0 && len == sizeof(val))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:423 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 26. C/C++ 不安全内存操作函数

- Finding ID: `a68b58569129`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:445`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_RCVBUF, (void *)&val, &len) == 0 && len == sizeof(val))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:445 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 27. C/C++ 不安全内存操作函数

- Finding ID: `b62f0dfee960`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:1042`
- Scanner: rule-based-scanner

```text
if (getsockopt(sd, SOL_SOCKET, SO_ERROR, (void *)&val, &len) == 0
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:1042 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 28. C/C++ 不安全内存操作函数

- Finding ID: `2a979394b2ae`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socket.c:3101`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:3101 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 29. C/C++ 不安全内存操作函数

- Finding ID: `31ccf6803d83`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/socks.c:327`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socks.c:327 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 30. 疑似硬编码密钥或口令

- Finding ID: `1b4636d0f797`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/ssl_openssl.c:609`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.c:609 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 31. C/C++ 不安全内存操作函数

- Finding ID: `2f5708c6a4c5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/status.c:237`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/status.c:237 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 32. C/C++ 不安全内存操作函数

- Finding ID: `76219a4ce77b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/tun.c:3021`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.c:3021 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 33. C/C++ 不安全内存操作函数

- Finding ID: `dad9c5664249`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/win32.c:913`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:913 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 34. C/C++ 不安全内存操作函数

- Finding ID: `1203d8fde65e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/win32.c:926`
- Scanner: rule-based-scanner

```text
strcpy(p, force_path);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:926 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 35. C/C++ 不安全内存操作函数

- Finding ID: `e7960b983ad9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpn/win32.c:971`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:971 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 36. C/C++ 不安全内存操作函数

- Finding ID: `56eb0393ce0c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpnserv/interactive.c:2095`
- Scanner: rule-based-scanner

```text
strcpy(addr_list + offset, addresses[j]);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:2095 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 37. C/C++ 不安全内存操作函数

- Finding ID: `12e3c1878f19`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/openvpnserv/interactive.c:2769`
- Scanner: rule-based-scanner

```text
strcpy(pos, addresses[i]);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:2769 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 38. C/C++ 不安全内存操作函数

- Finding ID: `c0bd52b55972`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/plugins/auth-pam/auth-pam.c:347`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/auth-pam.c:347 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 39. C/C++ 不安全内存操作函数

- Finding ID: `7fc4c96c3d7f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `src/plugins/auth-pam/utils.c:82`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/utils.c:82 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 40. This Renovate configuration does not set a minimum release age. Newly published packages can be malicious or unstable. Add `"minimumReleaseAge": "7 days"` within a `packageRules` entry to wait 7 days before proposing updates to newly published package versions. Set `"minimumReleaseAge": false` to set an exception for minimal release age for the package rule. Added in: v42

- Finding ID: `bf49daa23cda`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `renovate.json:4`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.renovate.renovate-missing-minimum-release-age.renovate-missing-minimum-release-age` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | renovate.json:4 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.renovate.renovate-missing-minimum-release-age.renovate-missing-minimum-release-age` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 41. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `985c505517b5`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/options_util.c:51`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/options_util.c:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 42. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `7e6546d70134`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/options_util.c:84`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/options_util.c:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 43. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `4b30478a06e2`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:103`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 44. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `43f7281b15bd`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:177`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:177 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 45. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `e0232954e18b`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:211`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:211 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 46. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `d439510bdf8e`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_ncp.c:218`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_ncp.c:218 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 47. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `66dd3b921f96`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_verify.c:871`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_verify.c:871 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 48. Avoid using 'strtok()'. This function directly modifies the first argument buffer, permanently erasing the delimiter character. Use 'strtok_r()' instead.

- Finding ID: `36775b886846`
- Category: CWE-676: Use of Potentially Dangerous Function
- Severity: Medium
- Confidence: Medium
- Location: `src/openvpn/ssl_verify.c:881`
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
| 定位到具体文件与代码行 | Supported | semgrep | src/openvpn/ssl_verify.c:881 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `c.lang.security.insecure-use-strtok-fn.insecure-use-strtok-fn` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 49. 整数运算可能溢出

- Finding ID: `07295a48ba75`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/base64.c:57`
- Scanner: rule-based-scanner

```text
size_t out_size = (size_t)size * 4 / 3 + 4;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/base64.c:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 50. 整数运算可能溢出

- Finding ID: `9c3f34d0a586`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/buffer.h:1152`
- Scanner: rule-based-scanner

```text
size_t size;               /* current number of entries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/buffer.h:1152 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 51. 整数运算可能溢出

- Finding ID: `4045825302b3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/buffer.h:1153`
- Scanner: rule-based-scanner

```text
size_t max_size;           /* maximum size list should grow to */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/buffer.h:1153 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 52. 整数运算可能溢出

- Finding ID: `db565bc500c1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/console_builtin.c:69`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/console_builtin.c:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 53. 整数运算可能溢出

- Finding ID: `479b637059d2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto.c:1560`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto.c:1560 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 54. 整数运算可能溢出

- Finding ID: `f97655c6b342`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto_epoch.c:67`
- Scanner: rule-based-scanner

```text
size_t out_offset = (block - 1) * digest_size;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_epoch.c:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 55. 整数运算可能溢出

- Finding ID: `3216439ffaac`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto_mbedtls_legacy.c:698`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_mbedtls_legacy.c:698 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 56. 整数运算可能溢出

- Finding ID: `9bc93c4f9d58`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/crypto_mbedtls_legacy.c:713`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/crypto_mbedtls_legacy.c:713 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 57. 整数运算可能溢出

- Finding ID: `0448f6af9891`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/cryptoapi.c:365`
- Scanner: rule-based-scanner

```text
int derlen = ecdsa_bin2der(sig, (int)len, *siglen);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/cryptoapi.c:365 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 58. 整数运算可能溢出

- Finding ID: `7d80995ce975`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/cryptoapi.c:408`
- Scanner: rule-based-scanner

```text
int saltlen = (int)tbslen; /* digest size by default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/cryptoapi.c:408 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 59. 整数运算可能溢出

- Finding ID: `521faef0a7b0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dco_linux.c:344`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dco_linux.c:344 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 60. 整数运算可能溢出

- Finding ID: `33e91e3b7df4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:67`
- Scanner: rule-based-scanner

```text
const int len = p[i + 1]; /* get option length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 61. 整数运算可能溢出

- Finding ID: `2c1a315f9853`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:98`
- Scanner: rule-based-scanner

```text
const int len = p[i + 1]; /* get option length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:98 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 62. 整数运算可能溢出

- Finding ID: `f111c792af71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:110`
- Scanner: rule-based-scanner

```text
const int owlen = len + 2; /* len of data to overwrite */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:110 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 63. 整数运算可能溢出

- Finding ID: `d7f65125c059`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:135`
- Scanner: rule-based-scanner

```text
const int len = p[i + 1]; /* get option length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:135 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 64. 整数运算可能溢出

- Finding ID: `f1d7f819dd71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/dhcp.c:216`
- Scanner: rule-based-scanner

```text
const size_t size = len * sizeof(uint32_t);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/dhcp.c:216 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 65. 整数运算可能溢出

- Finding ID: `a0a64b88882c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/env_set.c:332`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/env_set.c:332 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 66. 整数运算可能溢出

- Finding ID: `e77ee9ec04a7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:51`
- Scanner: rule-based-scanner

```text
static int mute_cutoff;        /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 67. 整数运算可能溢出

- Finding ID: `13fc16d1c3c5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:52`
- Scanner: rule-based-scanner

```text
static int mute_count;         /* GLOBAL */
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

### 68. 整数运算可能溢出

- Finding ID: `c6f10b8e84c2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:209`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:209 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 69. 整数运算可能溢出

- Finding ID: `263f5a92e2b2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:597`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:597 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 70. 整数运算可能溢出

- Finding ID: `2336f5289d0c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:598`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:598 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 71. 整数运算可能溢出

- Finding ID: `82588514a2c4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/error.c:599`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/error.c:599 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 72. 整数运算可能溢出

- Finding ID: `041f509e6f93`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/event.c:913`
- Scanner: rule-based-scanner

```text
int maxfd;    /* largest fd seen so far, always < capacity */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/event.c:913 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 73. 整数运算可能溢出

- Finding ID: `63244ec211e6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/event.c:914`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/event.c:914 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 74. 整数运算可能溢出

- Finding ID: `498dffd11a2a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/forward.c:861`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/forward.c:861 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 75. 整数运算可能溢出

- Finding ID: `c98e89901aa1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/forward.c:1432`
- Scanner: rule-based-scanner

```text
const int min_ipv6 = ip_hdr_offset + sizeof(struct openvpn_ipv6hdr) + sizeof(uint16_t) * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/forward.c:1432 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 76. 整数运算可能溢出

- Finding ID: `28d633b546d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/init.c:426`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:426 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 77. 整数运算可能溢出

- Finding ID: `f81d62997eb4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/init.c:1491`
- Scanner: rule-based-scanner

```text
int metric = -1; /* no metric set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/init.c:1491 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 78. 整数运算可能溢出

- Finding ID: `1c1fda58b455`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:363`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:363 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 79. 整数运算可能溢出

- Finding ID: `47d5c218f516`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:939`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:939 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 80. 整数运算可能溢出

- Finding ID: `1738707d9209`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:1280`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:1280 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 81. 整数运算可能溢出

- Finding ID: `52aada1e0a86`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:1411`
- Scanner: rule-based-scanner

```text
int fd = (*man->persist.callback.network_change)(man->persist.callback.arg, samenetwork);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:1411 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 82. 整数运算可能溢出

- Finding ID: `3ff8eba11104`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.c:3011`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.c:3011 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 83. 整数运算可能溢出

- Finding ID: `65f91d8be987`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/manage.h:241`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/manage.h:241 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 84. 整数运算可能溢出

- Finding ID: `97c4a27c5aa0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.c:328`
- Scanner: rule-based-scanner

```text
int byte = sizeof(ma->v6.addr) - 1; /* rightmost byte in address */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mroute.c:328 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 85. 整数运算可能溢出

- Finding ID: `e00f81c1ecb9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.h:133`
- Scanner: rule-based-scanner

```text
unsigned int cache_generation;           /* incremented when route added */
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

### 86. 整数运算可能溢出

- Finding ID: `521a33e9e006`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.h:134`
- Scanner: rule-based-scanner

```text
int ageable_ttl_secs;                    /* host route cache entry time-to-live*/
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

### 87. 整数运算可能溢出

- Finding ID: `3d3e9147c1fe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/mroute.h:135`
- Scanner: rule-based-scanner

```text
int n_net_len;                           /* length of net_len array */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/mroute.h:135 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 88. 整数运算可能溢出

- Finding ID: `3d55b7fcff2b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:115`
- Scanner: rule-based-scanner

```text
int route_count;         /* number of routes (including cached routes) owned by this instance */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 89. 整数运算可能溢出

- Finding ID: `7cb3a1a81bf1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:140`
- Scanner: rule-based-scanner

```text
int n_clients_delta;    /* added to multi_context.n_clients when instance is closed */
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

### 90. 整数运算可能溢出

- Finding ID: `013344260566`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:146`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:146 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 91. 整数运算可能溢出

- Finding ID: `b5b5ff29f0ef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/multi.h:188`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/multi.h:188 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 92. 整数运算可能溢出

- Finding ID: `a82afc5406d2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/networking_sitnl.c:463`
- Scanner: rule-based-scanner

```text
size_t len = n->nlmsg_len - NLMSG_LENGTH(sizeof(*r));
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/networking_sitnl.c:463 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 93. 整数运算可能溢出

- Finding ID: `c66113eb73b0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/occ.h:75`
- Scanner: rule-based-scanner

```text
int op;    /* OCC opcode to send to peer */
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

### 94. 整数运算可能溢出

- Finding ID: `4502ae7f9b35`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/occ.h:76`
- Scanner: rule-based-scanner

```text
int delta; /* determine packet size to send by using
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

### 95. 整数运算可能溢出

- Finding ID: `e3502237992e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:299`
- Scanner: rule-based-scanner

```text
int occ_op; /* INIT to -1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:299 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 96. 整数运算可能溢出

- Finding ID: `21a07415cf72`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:307`
- Scanner: rule-based-scanner

```text
int original_recv_size;   /* temporary */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:307 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 97. 整数运算可能溢出

- Finding ID: `ba5ec24c858b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:308`
- Scanner: rule-based-scanner

```text
int max_recv_size_local;  /* max packet size received */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:308 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 98. 整数运算可能溢出

- Finding ID: `af10f10957de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:309`
- Scanner: rule-based-scanner

```text
int max_recv_size_remote; /* max packet size received by remote */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:309 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 99. 整数运算可能溢出

- Finding ID: `54df6b32fc45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:310`
- Scanner: rule-based-scanner

```text
int max_send_size_local;  /* max packet size sent */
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

### 100. 整数运算可能溢出

- Finding ID: `efbc2f9b83d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:311`
- Scanner: rule-based-scanner

```text
int max_send_size_remote; /* max packet size sent by remote */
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

### 101. 整数运算可能溢出

- Finding ID: `1119c7e82408`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/openvpn.h:454`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/openvpn.h:454 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 102. 整数运算可能溢出

- Finding ID: `a397c183cea2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.c:2056`
- Scanner: rule-based-scanner

```text
const size_t elem_size = sizeof(*l->array);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.c:2056 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 103. 整数运算可能溢出

- Finding ID: `b5dfae44416b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.c:4807`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.c:4807 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 104. 整数运算可能溢出

- Finding ID: `fc81097cdda7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:127`
- Scanner: rule-based-scanner

```text
int tun_mtu;          /* MTU of tun device */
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

### 105. 整数运算可能溢出

- Finding ID: `e170858bed7a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:128`
- Scanner: rule-based-scanner

```text
int occ_mtu;          /* if non-null, this is the MTU we announce to peers in OCC */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:128 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 106. 整数运算可能溢出

- Finding ID: `a999270b02e4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:129`
- Scanner: rule-based-scanner

```text
int tun_mtu_max;      /* maximum MTU that can be pushed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:129 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 107. 整数运算可能溢出

- Finding ID: `603bce18d834`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:134`
- Scanner: rule-based-scanner

```text
int link_mtu;          /* MTU of device over which tunnel packets pass via TCP/UDP */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:134 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 108. 整数运算可能溢出

- Finding ID: `510609fca730`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:136`
- Scanner: rule-based-scanner

```text
int tls_mtu;           /* Maximum MTU for the control channel messages */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:136 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 109. 整数运算可能溢出

- Finding ID: `36ea4e378c5b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:139`
- Scanner: rule-based-scanner

```text
int mtu_discover_type;          /* used if OS supports setting Path MTU discovery options on socket */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:139 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 110. 整数运算可能溢出

- Finding ID: `12ba873c4d5b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:141`
- Scanner: rule-based-scanner

```text
int fragment;                   /* internal fragmentation size */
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

### 111. 整数运算可能溢出

- Finding ID: `32329cb36784`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:144`
- Scanner: rule-based-scanner

```text
int mssfix;                     /* Upper bound on TCP MSS */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:144 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 112. 整数运算可能溢出

- Finding ID: `e42febc5a63c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:150`
- Scanner: rule-based-scanner

```text
int explicit_exit_notification; /* Explicitly tell peer when we are exiting via OCC_EXIT or
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:150 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 113. 整数运算可能溢出

- Finding ID: `f948369ebe58`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:324`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:324 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 114. 整数运算可能溢出

- Finding ID: `218fa50ff1b8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:340`
- Scanner: rule-based-scanner

```text
int keepalive_ping; /* a proxy for ping/ping-restart */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:340 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 115. 整数运算可能溢出

- Finding ID: `b5f8553a842b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:346`
- Scanner: rule-based-scanner

```text
int session_timeout;    /* Force-kill session after n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:346 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 116. 整数运算可能溢出

- Finding ID: `97b3db9ff1b4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:348`
- Scanner: rule-based-scanner

```text
int ping_send_timeout;  /* Send a TCP/UDP ping to remote every n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:348 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 117. 整数运算可能溢出

- Finding ID: `195b2e80e505`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:349`
- Scanner: rule-based-scanner

```text
int ping_rec_timeout;   /* Expect a TCP/UDP ping from remote at least once every n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:349 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 118. 整数运算可能溢出

- Finding ID: `67833f6da2e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:355`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:355 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 119. 整数运算可能溢出

- Finding ID: `059562a3de33`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:365`
- Scanner: rule-based-scanner

```text
int resolve_retry_seconds; /* If hostname resolve fails, retry for n seconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:365 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 120. 整数运算可能溢出

- Finding ID: `6313abca05ab`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:470`
- Scanner: rule-based-scanner

```text
unsigned int server_netbits_ipv6;    /* IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:470 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 121. 整数运算可能溢出

- Finding ID: `5cfcc51ad8f8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:495`
- Scanner: rule-based-scanner

```text
int ifconfig_ipv6_pool_netbits;          /* IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:495 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 122. 整数运算可能溢出

- Finding ID: `f2e7a02ef20e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:521`
- Scanner: rule-based-scanner

```text
int push_ifconfig_ipv6_netbits;            /* IPv6 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:521 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 123. 整数运算可能溢出

- Finding ID: `db69e93fa01d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:616`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:616 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 124. 整数运算可能溢出

- Finding ID: `8b8e645986cf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options.h:623`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options.h:623 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 125. 整数运算可能溢出

- Finding ID: `bbfe07152d5f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/options_util.c:234`
- Scanner: rule-based-scanner

```text
size_t len = strlen(&line[*i]);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/options_util.c:234 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 126. 整数运算可能溢出

- Finding ID: `49899b370ef2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/otime.h:124`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/otime.h:124 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 127. 整数运算可能溢出

- Finding ID: `35cf56dd3d90`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/packet_id.h:119`
- Scanner: rule-based-scanner

```text
int time_backtrack;          /* set from --replay-window */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/packet_id.h:119 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 128. 整数运算可能溢出

- Finding ID: `70a74da87565`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/pkcs11_openssl.c:175`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/pkcs11_openssl.c:175 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 129. 整数运算可能溢出

- Finding ID: `42dd56050a62`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/pkcs11_openssl.c:250`
- Scanner: rule-based-scanner

```text
int derlen = ecdsa_bin2der(sig, (int)*siglen, siglen_max);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/pkcs11_openssl.c:250 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 130. 整数运算可能溢出

- Finding ID: `1f9733a9347b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/platform.c:547`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/platform.c:547 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 131. 整数运算可能溢出

- Finding ID: `7b43c3896ab6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/plugin.c:341`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/plugin.c:341 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 132. 整数运算可能溢出

- Finding ID: `f73b603d5f8a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/pool.c:614`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/pool.c:614 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 133. 整数运算可能溢出

- Finding ID: `98dd0ad41f41`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/push.c:810`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/push.c:810 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 134. 整数运算可能溢出

- Finding ID: `3edebe154446`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/reliable.h:82`
- Scanner: rule-based-scanner

```text
size_t n_acks; /* Number of acks received for packets with higher PID.
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/reliable.h:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 135. 整数运算可能溢出

- Finding ID: `08b28dd5da0d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.c:3861`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3861 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 136. 整数运算可能溢出

- Finding ID: `e1724e84a466`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.c:3892`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.c:3892 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 137. 整数运算可能溢出

- Finding ID: `6fd190d85d48`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:69`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 138. 整数运算可能溢出

- Finding ID: `7758580d8329`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:97`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 139. 整数运算可能溢出

- Finding ID: `a9b1331a8175`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:113`
- Scanner: rule-based-scanner

```text
unsigned int flags; /* RG_x flags, see route_option-list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:113 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 140. 整数运算可能溢出

- Finding ID: `d4438bd1e7cb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:136`
- Scanner: rule-based-scanner

```text
unsigned int flags; /* RT_ flags, see route_ipv4 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:136 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 141. 整数运算可能溢出

- Finding ID: `06b6dc2022b7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:184`
- Scanner: rule-based-scanner

```text
int n_addrs;                                         /* len of addrs, may be 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:184 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 142. 整数运算可能溢出

- Finding ID: `5a3f561cf892`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:223`
- Scanner: rule-based-scanner

```text
int n_addrs;                /* len of addrs, may be 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:223 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 143. 整数运算可能溢出

- Finding ID: `d1c6819a5d06`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:238`
- Scanner: rule-based-scanner

```text
unsigned int flags;            /* RG_x flags */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:238 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 144. 整数运算可能溢出

- Finding ID: `e92bd1da6ac8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:245`
- Scanner: rule-based-scanner

```text
unsigned int iflags;                  /* RL_ flags, see route_list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:245 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 145. 整数运算可能溢出

- Finding ID: `2fb7ff612fca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:247`
- Scanner: rule-based-scanner

```text
unsigned int spec_flags;              /* RTSA_ flags, route_special_addr */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:247 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 146. 整数运算可能溢出

- Finding ID: `7a502ecc1cf0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:254`
- Scanner: rule-based-scanner

```text
unsigned int flags;                  /* RG_x flags, see route_option_list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:254 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 147. 整数运算可能溢出

- Finding ID: `9c7b35811a38`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/route.h:403`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/route.h:403 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 148. 整数运算可能溢出

- Finding ID: `a695f1e572c4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/run_command.c:39`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/run_command.c:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 149. 整数运算可能溢出

- Finding ID: `f416874d37eb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/schedule.h:46`
- Scanner: rule-based-scanner

```text
unsigned int pri;              /* random treap priority */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/schedule.h:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 150. 整数运算可能溢出

- Finding ID: `5f34f8b86371`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/shaper.h:159`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/shaper.h:159 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 151. 整数运算可能溢出

- Finding ID: `0489040dacc7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/sig.c:389`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/sig.c:389 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 152. 整数运算可能溢出

- Finding ID: `5c6a36b4fe5c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.c:950`
- Scanner: rule-based-scanner

```text
int v6only = ipv6only ? 1 : 0; /* setsockopt must have an "int" */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.c:950 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 153. 整数运算可能溢出

- Finding ID: `41ef69097fdd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.h:95`
- Scanner: rule-based-scanner

```text
int mtu_changed; /* Set to true when mtu value is changed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.h:95 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 154. 整数运算可能溢出

- Finding ID: `df810acba3cc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket.h:207`
- Scanner: rule-based-scanner

```text
int mtu; /* OS discovered MTU, or 0 if unknown */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket.h:207 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 155. 整数运算可能溢出

- Finding ID: `b8d52ecff1f5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/socket_util.c:602`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/socket_util.c:602 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 156. 整数运算可能溢出

- Finding ID: `3a686581624f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:71`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:71 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 157. 整数运算可能溢出

- Finding ID: `a27df0eb6cd1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:72`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 158. 整数运算可能溢出

- Finding ID: `f307a2da0fcb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:73`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:73 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 159. 整数运算可能溢出

- Finding ID: `800b777e64a9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:74`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:74 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 160. 整数运算可能溢出

- Finding ID: `9364a422fea1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:2192`
- Scanner: rule-based-scanner

```text
const size_t len = (size * 2) + 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:2192 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 161. 整数运算可能溢出

- Finding ID: `9a499032c6ae`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl.c:2648`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl.c:2648 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 162. 整数运算可能溢出

- Finding ID: `7f9faa1eff4c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:233`
- Scanner: rule-based-scanner

```text
int initial_opcode;                    /* our initial P_ opcode */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:233 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 163. 整数运算可能溢出

- Finding ID: `820eda2aaf56`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:503`
- Scanner: rule-based-scanner

```text
int initial_opcode;           /* our initial P_ opcode */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:503 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 164. 整数运算可能溢出

- Finding ID: `1c71408967b2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:637`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:637 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 165. 整数运算可能溢出

- Finding ID: `5108ceae592b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_common.h:638`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_common.h:638 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 166. 整数运算可能溢出

- Finding ID: `19e313bc3e91`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_openssl.c:88`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.c:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 167. 整数运算可能溢出

- Finding ID: `753974fd99a4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_openssl.c:2046`
- Scanner: rule-based-scanner

```text
static const int biofp_reopen_interval = 600; /* GLOBAL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.c:2046 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 168. 整数运算可能溢出

- Finding ID: `fbf54c3266d2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_openssl.h:59`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_openssl.h:59 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 169. 整数运算可能溢出

- Finding ID: `406bc46627a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_verify_mbedtls.c:222`
- Scanner: rule-based-scanner

```text
for (size_t i = 0; i < *bignum_length; i++)
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_verify_mbedtls.c:222 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 170. 整数运算可能溢出

- Finding ID: `2501a21e6251`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/ssl_verify_mbedtls.c:360`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/ssl_verify_mbedtls.c:360 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 171. 整数运算可能溢出

- Finding ID: `ba48c1fe20c5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.c:205`
- Scanner: rule-based-scanner

```text
size_t extra = dstlen ? 2 : 1; /* space for comma and NUL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.c:205 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 172. 整数运算可能溢出

- Finding ID: `f42df7aaeccc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:159`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:159 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 173. 整数运算可能溢出

- Finding ID: `0a2f96cd82b0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:183`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:183 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 174. 整数运算可能溢出

- Finding ID: `14f8d3ca2b8d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:186`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:186 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 175. 整数运算可能溢出

- Finding ID: `20e02362d7cd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/tun.h:237`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/tun.h:237 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 176. 整数运算可能溢出

- Finding ID: `6cabb1502f70`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/win32.c:62`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 177. 整数运算可能溢出

- Finding ID: `65f6473070b4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/win32.c:63`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/win32.c:63 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 178. 整数运算可能溢出

- Finding ID: `688224589777`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/xkey_common.h:166`
- Scanner: rule-based-scanner

```text
int emLen = (modBits - 1 + 7) / 8; /* ceil((modBits - 1)/8) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/xkey_common.h:166 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 179. 整数运算可能溢出

- Finding ID: `149805772518`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpn/xkey_helper.c:73`
- Scanner: rule-based-scanner

```text
unsigned int len = (unsigned int)*buflen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpn/xkey_helper.c:73 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 180. 整数运算可能溢出

- Finding ID: `3914985c8279`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/msica_arg.c:56`
- Scanner: rule-based-scanner

```text
size_t argument_size = (wcslen(argument) + 1) * sizeof(WCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/msica_arg.c:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 181. 整数运算可能溢出

- Finding ID: `1a8130168820`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/msica_arg.c:76`
- Scanner: rule-based-scanner

```text
size_t argument_size = (wcslen(argument) + 1) * sizeof(WCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/msica_arg.c:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 182. 整数运算可能溢出

- Finding ID: `025e694fc864`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/msica_arg.c:94`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/msica_arg.c:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 183. 整数运算可能溢出

- Finding ID: `d629d83a6b9b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnmsica/openvpnmsica.c:1019`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnmsica/openvpnmsica.c:1019 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 184. 整数运算可能溢出

- Finding ID: `d0a3ad7130b0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1017`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1017 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 185. 整数运算可能溢出

- Finding ID: `6f93c0fe9bd4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1043`
- Scanner: rule-based-scanner

```text
size_t ncmdline = wcslen(fmt) + 11 /*if_index*/ + wcslen(action) + wcslen(addr)
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1043 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 186. 整数运算可能溢出

- Finding ID: `65e7527ee473`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:1402`
- Scanner: rule-based-scanner

```text
size_t length = (wcslen(string) + 1) * sizeof(wchar_t);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:1402 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 187. 整数运算可能溢出

- Finding ID: `58da7d6ae1db`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/interactive.c:2287`
- Scanner: rule-based-scanner

```text
const size_t glyph_size = sizeof(*domains);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/interactive.c:2287 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 188. 整数运算可能溢出

- Finding ID: `6d1dafe49b29`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/openvpnserv/validate.c:263`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/openvpnserv/validate.c:263 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 189. 整数运算可能溢出

- Finding ID: `6033635cdea1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/plugins/auth-pam/auth-pam.c:431`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/auth-pam.c:431 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 190. 整数运算可能溢出

- Finding ID: `717fba7bd653`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/plugins/auth-pam/auth-pam.c:690`
- Scanner: rule-based-scanner

```text
int j; /* checked after loop */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/auth-pam.c:690 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 191. 整数运算可能溢出

- Finding ID: `9de0b42d6c48`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/plugins/auth-pam/utils.c:51`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/plugins/auth-pam/utils.c:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 192. 整数运算可能溢出

- Finding ID: `b191d6140357`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tapctl/error.c:25`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tapctl/error.c:25 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 193. 整数运算可能溢出

- Finding ID: `3e3cb082821d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tapctl/tap.c:1178`
- Scanner: rule-based-scanner

```text
size_t hwid_size = (wcszlen(szzDeviceHardwareIDs) + 1) * sizeof(WCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tapctl/tap.c:1178 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 194. 整数运算可能溢出

- Finding ID: `949c5501aede`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `src/tapctl/tap.c:1179`
- Scanner: rule-based-scanner

```text
size_t name_size = (wcslen(szName) + 1) * sizeof(WCHAR);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/tapctl/tap.c:1179 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |
