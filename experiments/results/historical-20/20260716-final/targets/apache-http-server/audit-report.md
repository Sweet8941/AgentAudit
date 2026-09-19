# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\httpd-trunk`
- Source files: 485
- Languages: C(309), C/C++(172), Shell(4)
- Frameworks: None detected
- Dependency files: None found
- Entry points: 0
- Symbols indexed: 0
- Data-flow facts: 994

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 483
- Critical / High: 116
- Priority triage: 2
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 483
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 483
- Evidence ledger entries: 1595

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 487 | 6.63s | Rule scanner completed with 487 finding(s). | experiments\results\historical-20\20260716-final\targets\apache-http-server\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 20 | 105.11s | Semgrep completed with 20 finding(s). | experiments\results\historical-20\20260716-final\targets\apache-http-server\tool-execution\semgrep-execution.json |
| gitleaks | completed | 4 | 1.72s | Gitleaks completed with 4 finding(s). | experiments\results\historical-20\20260716-final\targets\apache-http-server\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `modules/lua/lua_request.c` | 2190 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `support/config.m4` | 1 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| High | review | Buffer Overflow | `include/http_config.h` | 272 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/http_config.h` | 834 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/util_script.h` | 192 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/util_script.h` | 197 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/util_script.h` | 198 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/util_script.h` | 208 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/util_script.h` | 214 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/util_script.h` | 215 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Secret Exposure | `modules/aaa/mod_auth_form.c` | 96 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Buffer Overflow | `modules/aaa/mod_authn_socache.c` | 276 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/aaa/mod_authnz_ldap.c` | 320 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/aaa/mod_authnz_ldap.c` | 324 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/netware/mod_nw_ssl.c` | 555 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/netware/mod_nw_ssl.c` | 605 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 521 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 524 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 556 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 560 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 580 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 690 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/arch/win32/mod_isapi.c` | 1488 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/core/mod_macro.c` | 626 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/core/mod_macro.c` | 630 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/dav/main/mod_dav.c` | 1901 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/filters/mod_charset_lite.c` | 494 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/filters/mod_include.c` | 242 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/filters/mod_xml2enc.c` | 298 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/filters/sed0.c` | 50 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/filters/sed1.c` | 83 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/generators/mod_autoindex.c` | 2134 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/generators/mod_autoindex.c` | 2150 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/generators/mod_cgid.c` | 943 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/http2/h2.h` | 144 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/http2/h2_proxy_util.c` | 943 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/http2/h2_util.c` | 74 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/ldap/util_ldap_cache_mgr.c` | 125 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/loggers/mod_log_forensic.c` | 214 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/lua/mod_lua.c` | 875 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/lua/mod_lua.c` | 876 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/mappers/mod_rewrite.c` | 458 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/md/md_result.c` | 87 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/md/md_result.c` | 120 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/md/md_result.c` | 132 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/metadata/mod_headers.c` | 655 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/metadata/mod_headers.c` | 656 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/metadata/mod_mime_magic.c` | 223 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/metadata/mod_mime_magic.c` | 1308 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/metadata/mod_remoteip.c` | 798 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy.c` | 993 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_balancer.c` | 1154 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_balancer.c` | 1160 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_balancer.c` | 1224 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_balancer.c` | 1230 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_ftp.c` | 749 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_ftp.c` | 833 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/mod_proxy_ftp.c` | 840 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Secret Exposure | `modules/proxy/mod_proxy_ftp.c` | 1119 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Buffer Overflow | `modules/proxy/proxy_util.c` | 1040 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/proxy_util.c` | 1047 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/proxy_util.c` | 1053 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/proxy/proxy_util.c` | 1061 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/ssl/ssl_engine_io.c` | 562 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/ssl/ssl_engine_io.c` | 575 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/ssl/ssl_engine_io.c` | 593 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `modules/ssl/ssl_engine_io.c` | 602 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/log.c` | 1118 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/log.c` | 1386 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/log.c` | 1558 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/log.c` | 1560 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/netware/mpm_netware.c` | 556 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/netware/mpm_netware.c` | 733 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/netware/mpm_netware.c` | 1198 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/netware/mpm_netware.c` | 1240 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/child.c` | 374 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/child.c` | 377 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/child.c` | 679 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/child.c` | 682 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/mpm_winnt.c` | 594 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/service.c` | 153 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/mpm/winnt/service.c` | 788 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/request.c` | 1241 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/request.c` | 2402 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/request.c` | 2404 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util.c` | 1034 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util.c` | 1046 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util.c` | 1053 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util.c` | 1089 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util.c` | 1096 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_filter.c` | 619 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_regex.c` | 177 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 459 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 460 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 491 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 606 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 734 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 735 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 737 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 738 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 742 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 750 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 757 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 762 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 812 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 821 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 832 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 878 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `server/util_script.c` | 899 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `support/ab.c` | 1702 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `support/ab.c` | 1913 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `support/htdigest.c` | 270 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `support/htpasswd.c` | 425 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `support/win32/wintty.c` | 71 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `support/win32/wintty.c` | 339 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | CWE-319: Cleartext Transmission of Sensitive Information | `modules/mappers/mod_rewrite.c` | 611 | Insecure WebSocket Detected. WebSocket Secure (wss) should be used for all WebSocket connections. | Needs Review | 0.50 |
| Medium | context | Integer Overflow | `include/http_core.h` | 590 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/http_core.h` | 605 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/http_core.h` | 710 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/http_core.h` | 711 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/http_core.h` | 950 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/scoreboard.h` | 151 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 121 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 123 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 130 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 136 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 157 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 158 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 159 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 160 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 180 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/util_ldap.h` | 182 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_auth_digest.c` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_auth_digest.c` | 117 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authn_dbd.c` | 157 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authn_dbd.c` | 253 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 68 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 71 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authnz_ldap.c` | 83 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/aaa/mod_authz_user.c` | 31 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/arch/netware/mod_nw_ssl.c` | 112 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/arch/win32/mod_isapi.h` | 111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/cache/cache_util.h` | 214 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/cache/cache_util.h` | 218 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/cache/cache_util.h` | 219 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/cache/mod_cache_disk.h` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/cache/mod_cache_disk.h` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/core/mod_macro.c` | 552 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/core/mod_macro.c` | 553 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/core/mod_macro.c` | 554 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/fs/dbm.c` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/fs/dbm.c` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/fs/lock.c` | 186 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/fs/repos.c` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/lock/locks.c` | 175 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 122 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 123 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 390 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 392 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 396 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 400 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 404 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 602 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 854 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 997 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 1000 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 1002 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 1302 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 1358 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 1364 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 1834 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 2157 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 2158 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 2159 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/mod_dav.h` | 2578 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/dav/main/props.c` | 176 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_brotli.c` | 516 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_buffer.c` | 41 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_charset_lite.c` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_charset_lite.c` | 93 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_charset_lite.c` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_reqtimeout.c` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_reqtimeout.c` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/mod_reqtimeout.c` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/regexp.c` | 144 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/regexp.c` | 397 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/regexp.h` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/regexp.h` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/sed0.c` | 929 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/filters/sed1.c` | 219 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/generators/mod_cgid.c` | 202 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/generators/mod_cgid.c` | 203 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/generators/mod_cgid.c` | 216 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/generators/mod_status.c` | 324 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/generators/mod_status.c` | 654 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/generators/mod_status.c` | 690 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http/http_etag.c` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http/http_filters.c` | 1179 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http/http_protocol.c` | 548 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http/mod_mime.c` | 85 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http/mod_mime.c` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2.h` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2.h` | 98 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2.h` | 99 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2.h` | 100 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2.h` | 101 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2.h` | 144 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 58 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 59 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 68 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 71 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 78 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 87 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 89 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_config.c` | 91 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_mplx.h` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_mplx.h` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_mplx.h` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_mplx.h` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_mplx.h` | 80 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_mplx.h` | 84 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_proxy_session.h` | 96 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_push.h` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_push.h` | 83 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_push.h` | 85 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.c` | 2093 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 89 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 108 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 110 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 112 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 113 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 114 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_session.h` | 131 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.c` | 1101 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.c` | 1102 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.c` | 1103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.c` | 1104 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.h` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.h` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.h` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.h` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_stream.h` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_task.h` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_task.h` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_task.h` | 87 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/h2_util.c` | 1166 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/mod_proxy_http2.c` | 70 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/http2/mod_proxy_http2.c` | 71 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 120 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ldap/util_ldap_cache.h` | 133 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/loggers/mod_log_config.c` | 204 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/loggers/mod_log_config.c` | 847 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/lua/lua_vmprep.h` | 104 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_actions.c` | 55 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_actions.c` | 189 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_alias.c` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_alias.c` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 230 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 231 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 251 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 264 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 266 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 268 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 269 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 270 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 271 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 272 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 2446 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 2622 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_negotiation.c` | 2812 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 257 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 299 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 301 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 315 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 318 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 321 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 322 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 327 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 328 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 338 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/mappers/mod_rewrite.c` | 339 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md.h` | 84 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md.h` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md.h` | 101 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md.h` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md.h` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_acme.c` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_acme.h` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_acme.h` | 247 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_curl.c` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_ocsp.c` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_status.h` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_status.h` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_status.h` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_status.h` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_status.h` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_time.c` | 279 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/md_time.c` | 293 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 54 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 55 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 58 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 68 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 83 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 84 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 95 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 96 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/md/mod_md_config.h` | 100 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/metadata/mod_mime_magic.c` | 130 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/metadata/mod_mime_magic.c` | 138 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/metadata/mod_mime_magic.c` | 140 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/metadata/mod_mime_magic.c` | 163 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/metadata/mod_setenvif.c` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 120 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 162 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 163 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 164 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 291 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 416 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 417 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 418 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 419 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 420 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 421 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 422 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 423 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 424 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 426 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 465 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 466 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 467 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 468 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 483 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 516 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 517 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 542 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 543 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy.h` | 554 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/mod_proxy_http.c` | 1008 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/proxy/proxy_util.c` | 54 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.c` | 58 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 91 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 93 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 96 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 104 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/session/mod_session.h` | 111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/slotmem/mod_slotmem_plain.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/slotmem/mod_slotmem_shm.c` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/slotmem/mod_slotmem_shm.c` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_engine_io.c` | 1990 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_engine_pphrase.c` | 146 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_private.h` | 561 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_private.h` | 562 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_private.h` | 755 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_util_stapling.c` | 138 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `modules/ssl/ssl_util_stapling.c` | 569 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `os/netware/os.h` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/log.c` | 1085 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 162 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 165 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 166 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 167 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 168 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 169 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 170 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 172 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 173 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 174 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 180 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 339 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 340 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 449 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/event/event.c` | 3747 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/mpmt_os2/mpmt_os2_child.c` | 296 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/netware/mpm_netware.c` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/netware/mpm_netware.c` | 129 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/prefork/prefork.c` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/winnt/mpm_winnt.c` | 880 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/winnt/mpm_winnt.c` | 1698 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/worker/worker.c` | 119 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm/worker/worker.c` | 2205 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_common.c` | 140 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_common.c` | 141 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_common.c` | 142 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_common.c` | 147 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_common.c` | 443 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_unix.c` | 211 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/mpm_unix.c` | 214 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/protocol.c` | 224 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/protocol.c` | 1821 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/request.c` | 447 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util.c` | 3389 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util.c` | 3390 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util.c` | 3406 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util.c` | 3407 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util_expr_parse.c` | 862 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util_expr_parse.c` | 1095 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util_expr_scan.c` | 1725 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util_expr_scan.c` | 2187 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `server/util_script.c` | 491 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 255 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 256 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 257 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 286 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 287 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 290 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 291 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 292 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 293 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 294 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 295 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 296 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 297 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 298 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 299 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 312 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 325 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 326 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 331 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 340 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 341 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 342 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 343 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 344 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 345 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 346 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 347 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 348 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 349 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/ab.c` | 362 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 96 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 98 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 99 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 100 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 101 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 104 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 105 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `support/htcacheclean.c` | 106 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `905a8ed1b398`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `modules/lua/lua_request.c:2190`
- Scanner: gitleaks

```text
key, "REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | modules/lua/lua_request.c:2190 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 2. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `7a610215b3fc`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `support/config.m4:1`
- Scanner: gitleaks

```text
htpasswd_LTFLAGS=""
REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | support/config.m4:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 3. C/C++ 不安全内存操作函数

- Finding ID: `edf6a7b33c10`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/http_config.h:272`
- Scanner: rule-based-scanner

```text
apr_status_t (*getstr) (void *buf, apr_size_t bufsiz, void *param);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_config.h:272 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 4. C/C++ 不安全内存操作函数

- Finding ID: `160e9fe2d446`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/http_config.h:834`
- Scanner: rule-based-scanner

```text
apr_status_t (*gets_func) (void *buf, apr_size_t bufsiz, void *param),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_config.h:834 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 5. C/C++ 不安全内存操作函数

- Finding ID: `668cb6799e51`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/util_script.h:192`
- Scanner: rule-based-scanner

```text
act like gets()
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_script.h:192 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 6. C/C++ 不安全内存操作函数

- Finding ID: `c5e19b629191`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/util_script.h:197`
- Scanner: rule-based-scanner

```text
int (*getsfunc) (char *, int, void *),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_script.h:197 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 7. C/C++ 不安全内存操作函数

- Finding ID: `da196398c9e7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/util_script.h:198`
- Scanner: rule-based-scanner

```text
void *getsfunc_data);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_script.h:198 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 8. C/C++ 不安全内存操作函数

- Finding ID: `90dda1be7de8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/util_script.h:208`
- Scanner: rule-based-scanner

```text
act like gets()
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_script.h:208 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 9. C/C++ 不安全内存操作函数

- Finding ID: `cf4e6d571f24`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/util_script.h:214`
- Scanner: rule-based-scanner

```text
int (*getsfunc) (char *, int, void *),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_script.h:214 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 10. C/C++ 不安全内存操作函数

- Finding ID: `074c0735c7e7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/util_script.h:215`
- Scanner: rule-based-scanner

```text
void *getsfunc_data, int module_index);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_script.h:215 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 11. 疑似硬编码密钥或口令

- Finding ID: `0150454a9a1b`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `modules/aaa/mod_auth_form.c:96`
- Scanner: rule-based-scanner

```text
conf->password = "httpd_password";
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_auth_form.c:96 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 12. C/C++ 不安全内存操作函数

- Finding ID: `2d071182a0c2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/aaa/mod_authn_socache.c:276`
- Scanner: rule-based-scanner

```text
strcpy(new_context, r->server->server_hostname);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authn_socache.c:276 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 13. C/C++ 不安全内存操作函数

- Finding ID: `a4c6ea2951c2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/aaa/mod_authnz_ldap.c:320`
- Scanner: rule-based-scanner

```text
strcat(filtbuf, ")");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:320 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 14. C/C++ 不安全内存操作函数

- Finding ID: `e903a6dce61f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/aaa/mod_authnz_ldap.c:324`
- Scanner: rule-based-scanner

```text
strcat(filtbuf, "))");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:324 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 15. C/C++ 不安全内存操作函数

- Finding ID: `431f6231c502`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/netware/mod_nw_ssl.c:555`
- Scanner: rule-based-scanner

```text
strcpy(new->key, key);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/netware/mod_nw_ssl.c:555 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 16. C/C++ 不安全内存操作函数

- Finding ID: `f088bdeb77e6`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/netware/mod_nw_ssl.c:605`
- Scanner: rule-based-scanner

```text
strcpy(new->key, key);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/netware/mod_nw_ssl.c:605 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 17. C/C++ 不安全内存操作函数

- Finding ID: `f5f9eaa3c4fa`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:521`
- Scanner: rule-based-scanner

```text
strcpy(buf_data, elts[i].key);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:521 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 18. C/C++ 不安全内存操作函数

- Finding ID: `67ac80cd607e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:524`
- Scanner: rule-based-scanner

```text
strcpy(buf_data, elts[i].val);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:524 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 19. C/C++ 不安全内存操作函数

- Finding ID: `1edb20ff6b74`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:556`
- Scanner: rule-based-scanner

```text
strcpy(buf_data, elts[i].key);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:556 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 20. C/C++ 不安全内存操作函数

- Finding ID: `68c5adf2fd91`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:560`
- Scanner: rule-based-scanner

```text
strcpy(buf_data, elts[i].val);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:560 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 21. C/C++ 不安全内存操作函数

- Finding ID: `198275593a74`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:580`
- Scanner: rule-based-scanner

```text
strcpy(buf_data, result);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:580 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 22. C/C++ 不安全内存操作函数

- Finding ID: `a70f0899b61e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:690`
- Scanner: rule-based-scanner

```text
strcpy(newstat, "Status: ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:690 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 23. C/C++ 不安全内存操作函数

- Finding ID: `fc9bc689bd0e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/arch/win32/mod_isapi.c:1488`
- Scanner: rule-based-scanner

```text
strcpy(cid->ecb->lpszLogData, "");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.c:1488 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 24. C/C++ 不安全内存操作函数

- Finding ID: `60a9b79ed198`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/core/mod_macro.c:626`
- Scanner: rule-based-scanner

```text
ap_assert(ml->next->getstr);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/core/mod_macro.c:626 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 25. C/C++ 不安全内存操作函数

- Finding ID: `c9613ce0a39f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/core/mod_macro.c:630`
- Scanner: rule-based-scanner

```text
return ml->next->getstr(buf, bufsize, ml->next->param);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/core/mod_macro.c:630 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 26. C/C++ 不安全内存操作函数

- Finding ID: `c7a785fb6166`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/dav/main/mod_dav.c:1901`
- Scanner: rule-based-scanner

```text
strcpy(s, elts[i].key);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.c:1901 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 27. C/C++ 不安全内存操作函数

- Finding ID: `222e70ac8b62`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/filters/mod_charset_lite.c:494`
- Scanner: rule-based-scanner

```text
strcpy(msgbuf, APLOGNO(02196) "xlate filter - incomplete char at end of input - ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_charset_lite.c:494 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 28. C/C++ 不安全内存操作函数

- Finding ID: `610c0931ef7d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/filters/mod_include.c:242`
- Scanner: rule-based-scanner

```text
debug__str = apr_pvsprintf(ctx->pool, fmt, ap);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_include.c:242 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 29. C/C++ 不安全内存操作函数

- Finding ID: `3f9fe843e970`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/filters/mod_xml2enc.c:298`
- Scanner: rule-based-scanner

```text
strcpy(str + match[1].rm_so + 5, r->content_type+match[1].rm_eo);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_xml2enc.c:298 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 30. C/C++ 不安全内存操作函数

- Finding ID: `515035731a33`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/filters/sed0.c:50`
- Scanner: rule-based-scanner

```text
error = apr_pvsprintf(commands->pool, fmt, args);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/sed0.c:50 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 31. C/C++ 不安全内存操作函数

- Finding ID: `e5ff023e8023`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/filters/sed1.c:83`
- Scanner: rule-based-scanner

```text
error = apr_pvsprintf(eval->pool, fmt, args);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/sed1.c:83 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 32. C/C++ 不安全内存操作函数

- Finding ID: `a622a264a6c5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/generators/mod_autoindex.c:2134`
- Scanner: rule-based-scanner

```text
strcpy(fval, ";F= ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_autoindex.c:2134 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 33. C/C++ 不安全内存操作函数

- Finding ID: `ca1302b68949`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/generators/mod_autoindex.c:2150`
- Scanner: rule-based-scanner

```text
strcpy(vval, ";V= ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_autoindex.c:2150 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 34. C/C++ 不安全内存操作函数

- Finding ID: `f2f1e26d6ecf`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/generators/mod_cgid.c:943`
- Scanner: rule-based-scanner

```text
strcpy(server_addr->sun_path, sockname);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_cgid.c:943 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 35. C/C++ 不安全内存操作函数

- Finding ID: `a30c0ef5102b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/http2/h2.h:144`
- Scanner: rule-based-scanner

```text
int http_status;            /* Store a possible HTTP status code that gets
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:144 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 36. C/C++ 不安全内存操作函数

- Finding ID: `10da4ff64a72`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/http2/h2_proxy_util.c:943`
- Scanner: rule-based-scanner

```text
strcpy(p + start + nlen, ctx->s + end);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_proxy_util.c:943 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 37. C/C++ 不安全内存操作函数

- Finding ID: `b5999cf4e644`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/http2/h2_util.c:74`
- Scanner: rule-based-scanner

```text
strcpy(buffer+offset, (i<datalen)? "..." : "");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_util.c:74 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 38. C/C++ 不安全内存操作函数

- Finding ID: `6af466668b80`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/ldap/util_ldap_cache_mgr.c:125`
- Scanner: rule-based-scanner

```text
strcpy(buf, s);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache_mgr.c:125 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 39. C/C++ 不安全内存操作函数

- Finding ID: `2486ad009e10`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/loggers/mod_log_forensic.c:214`
- Scanner: rule-based-scanner

```text
strcpy(h.pos, id);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/loggers/mod_log_forensic.c:214 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 40. C/C++ 不安全内存操作函数

- Finding ID: `6bb47c764883`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/lua/mod_lua.c:875`
- Scanner: rule-based-scanner

```text
if (cfg->getstr) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/lua/mod_lua.c:875 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 41. C/C++ 不安全内存操作函数

- Finding ID: `cddde2a99b6e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/lua/mod_lua.c:876`
- Scanner: rule-based-scanner

```text
apr_status_t rc = (cfg->getstr) (buf, bufsiz, cfg->param);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/lua/mod_lua.c:876 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 42. C/C++ 不安全内存操作函数

- Finding ID: `5bf6d347db31`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/mappers/mod_rewrite.c:458`
- Scanner: rule-based-scanner

```text
text = apr_pvsprintf(r->pool, fmt, ap);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:458 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 43. C/C++ 不安全内存操作函数

- Finding ID: `e7331a27ca4b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/md/md_result.c:87`
- Scanner: rule-based-scanner

```text
md_result_activity_setn(result, apr_pvsprintf(result->p, fmt, ap));
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_result.c:87 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 44. C/C++ 不安全内存操作函数

- Finding ID: `b75ca6f74292`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/md/md_result.c:120`
- Scanner: rule-based-scanner

```text
result->detail = apr_pvsprintf(result->p, fmt, ap);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_result.c:120 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 45. C/C++ 不安全内存操作函数

- Finding ID: `fb72a7a530a0`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/md/md_result.c:132`
- Scanner: rule-based-scanner

```text
result->detail = apr_pvsprintf(result->p, fmt, ap);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_result.c:132 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 46. C/C++ 不安全内存操作函数

- Finding ID: `07eab787fcef`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/metadata/mod_headers.c:655`
- Scanner: rule-based-scanner

```text
strcpy(ret + pmatch[0].rm_so, subs);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_headers.c:655 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 47. C/C++ 不安全内存操作函数

- Finding ID: `163981229284`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/metadata/mod_headers.c:656`
- Scanner: rule-based-scanner

```text
strcat(ret, remainder);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_headers.c:656 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 48. C/C++ 不安全内存操作函数

- Finding ID: `b83b19ddbdd5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/metadata/mod_mime_magic.c:223`
- Scanner: rule-based-scanner

```text
static char *getstr(server_rec *, char *, char *, int, int *);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_mime_magic.c:223 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 49. C/C++ 不安全内存操作函数

- Finding ID: `916fbc15e6f8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/metadata/mod_mime_magic.c:1308`
- Scanner: rule-based-scanner

```text
static char *getstr(server_rec *serv, register char *s, register char *p,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_mime_magic.c:1308 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 50. C/C++ 不安全内存操作函数

- Finding ID: `80988c845926`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/metadata/mod_remoteip.c:798`
- Scanner: rule-based-scanner

```text
strcpy(buf, hdr->v1.line);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_remoteip.c:798 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 51. C/C++ 不安全内存操作函数

- Finding ID: `e87a5b98452b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy.c:993`
- Scanner: rule-based-scanner

```text
strcpy(r->uri, servlet_uri);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.c:993 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 52. C/C++ 不安全内存操作函数

- Finding ID: `9759d2b68d1c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_balancer.c:1154`
- Scanner: rule-based-scanner

```text
strcpy(wsel->s->route, val);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_balancer.c:1154 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 53. C/C++ 不安全内存操作函数

- Finding ID: `f2b10546407a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_balancer.c:1160`
- Scanner: rule-based-scanner

```text
strcpy(wsel->s->redirect, val);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_balancer.c:1160 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 54. C/C++ 不安全内存操作函数

- Finding ID: `e3c192e144fa`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_balancer.c:1224`
- Scanner: rule-based-scanner

```text
strcpy(wsel->s->hcuri, val);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_balancer.c:1224 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 55. C/C++ 不安全内存操作函数

- Finding ID: `f7f3645cc65f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_balancer.c:1230`
- Scanner: rule-based-scanner

```text
strcpy(wsel->s->hcexpr, val);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_balancer.c:1230 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 56. C/C++ 不安全内存操作函数

- Finding ID: `ead121087303`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_ftp.c:749`
- Scanner: rule-based-scanner

```text
strcat(ctx->buffer, "\n"); /* re-append the newline */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_ftp.c:749 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 57. C/C++ 不安全内存操作函数

- Finding ID: `bce68a3455ae`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_ftp.c:833`
- Scanner: rule-based-scanner

```text
strcpy(&message[5], "****");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_ftp.c:833 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 58. C/C++ 不安全内存操作函数

- Finding ID: `fe416b831b0c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_ftp.c:840`
- Scanner: rule-based-scanner

```text
strcpy(message,"<unable to read result>");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_ftp.c:840 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 59. 疑似硬编码密钥或口令

- Finding ID: `833a87a53fc8`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/mod_proxy_ftp.c:1119`
- Scanner: rule-based-scanner

```text
password = "apache-proxy@";
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_ftp.c:1119 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 60. C/C++ 不安全内存操作函数

- Finding ID: `6185ddd1f004`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/proxy_util.c:1040`
- Scanner: rule-based-scanner

```text
strcpy(ret + doffs + pdiff + l2, domaine);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/proxy_util.c:1040 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 61. C/C++ 不安全内存操作函数

- Finding ID: `dfdedacb22ee`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/proxy_util.c:1047`
- Scanner: rule-based-scanner

```text
strcpy(ret + poffs + ddiff + l1, pathe);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/proxy_util.c:1047 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 62. C/C++ 不安全内存操作函数

- Finding ID: `cdf61633dcbd`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/proxy_util.c:1053`
- Scanner: rule-based-scanner

```text
strcpy(ret + poffs + l1, pathe);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/proxy_util.c:1053 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 63. C/C++ 不安全内存操作函数

- Finding ID: `5e8303cb3953`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/proxy/proxy_util.c:1061`
- Scanner: rule-based-scanner

```text
strcpy(ret + doffs + l2, domaine);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/proxy_util.c:1061 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 64. C/C++ 不安全内存操作函数

- Finding ID: `856279dd1c5e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/ssl/ssl_engine_io.c:562`
- Scanner: rule-based-scanner

```text
bio_filter_out_gets,     /* gets is never called */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_engine_io.c:562 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 65. C/C++ 不安全内存操作函数

- Finding ID: `db1122eadc91`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/ssl/ssl_engine_io.c:575`
- Scanner: rule-based-scanner

```text
bio_filter_in_gets,         /* gets is never called */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_engine_io.c:575 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 66. C/C++ 不安全内存操作函数

- Finding ID: `a1d1e1e57c26`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/ssl/ssl_engine_io.c:593`
- Scanner: rule-based-scanner

```text
BIO_meth_set_gets(bio_filter_out_method, &bio_filter_out_gets); /* gets is never called */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_engine_io.c:593 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 67. C/C++ 不安全内存操作函数

- Finding ID: `d1284582e4b3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `modules/ssl/ssl_engine_io.c:602`
- Scanner: rule-based-scanner

```text
BIO_meth_set_gets(bio_filter_in_method, &bio_filter_in_gets);   /* gets is never called */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_engine_io.c:602 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 68. C/C++ 不安全内存操作函数

- Finding ID: `1d8bec49fae4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/log.c:1118`
- Scanner: rule-based-scanner

```text
strcpy(errstr + len, APR_EOL_STR);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/log.c:1118 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 69. C/C++ 不安全内存操作函数

- Finding ID: `f39a69ec13ae`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/log.c:1386`
- Scanner: rule-based-scanner

```text
ap_escape_html(r->pool, apr_pvsprintf(r->pool, fmt,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/log.c:1386 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 70. C/C++ 不安全内存操作函数

- Finding ID: `76d9e622969a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/log.c:1558`
- Scanner: rule-based-scanner

```text
strcat(result, process->argv[i]);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/log.c:1558 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 71. C/C++ 不安全内存操作函数

- Finding ID: `b3143fb089ee`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/log.c:1560`
- Scanner: rule-based-scanner

```text
strcat(result, " ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/log.c:1560 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 72. C/C++ 不安全内存操作函数

- Finding ID: `3c2efa99768d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/netware/mpm_netware.c:556`
- Scanner: rule-based-scanner

```text
sprintf (threadName, "Apache_Worker %d", slot);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/netware/mpm_netware.c:556 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 73. C/C++ 不安全内存操作函数

- Finding ID: `24f2b9a959a8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/netware/mpm_netware.c:733`
- Scanner: rule-based-scanner

```text
ClearScreen (getscreenhandle());
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/netware/mpm_netware.c:733 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 74. C/C++ 不安全内存操作函数

- Finding ID: `bd8dbeb39ebd`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/netware/mpm_netware.c:1198`
- Scanner: rule-based-scanner

```text
ActivateScreen (getscreenhandle());
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/netware/mpm_netware.c:1198 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 75. C/C++ 不安全内存操作函数

- Finding ID: `1264029996f9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/netware/mpm_netware.c:1240`
- Scanner: rule-based-scanner

```text
ClearScreen (getscreenhandle());
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/netware/mpm_netware.c:1240 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 76. C/C++ 不安全内存操作函数

- Finding ID: `b8fdbf7ba613`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/child.c:374`
- Scanner: rule-based-scanner

```text
if (getsockname(nlsd, (struct sockaddr *)&ss_listen, &namelen) == SOCKET_ERROR) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/child.c:374 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 77. C/C++ 不安全内存操作函数

- Finding ID: `845592525330`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/child.c:377`
- Scanner: rule-based-scanner

```text
"winnt_accept: getsockname error on listening socket, "
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/child.c:377 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 78. C/C++ 不安全内存操作函数

- Finding ID: `1daff24a3a06`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/child.c:679`
- Scanner: rule-based-scanner

```text
if (getsockname(context->accept_socket, context->sa_server,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/child.c:679 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 79. C/C++ 不安全内存操作函数

- Finding ID: `392748e8226d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/child.c:682`
- Scanner: rule-based-scanner

```text
"getsockname failed");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/child.c:682 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 80. C/C++ 不安全内存操作函数

- Finding ID: `3457e88613ba`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/mpm_winnt.c:594`
- Scanner: rule-based-scanner

```text
strcpy(args[0], cmd);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/mpm_winnt.c:594 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 81. C/C++ 不安全内存操作函数

- Finding ID: `620d1e1d41bc`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/service.c:153`
- Scanner: rule-based-scanner

```text
sprintf(count, "%d...",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/service.c:153 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 82. C/C++ 不安全内存操作函数

- Finding ID: `b66d2dab49ab`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/mpm/winnt/service.c:788`
- Scanner: rule-based-scanner

```text
strcpy(launch_cmd + rc + 1, "\" -k runservice");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/service.c:788 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 83. C/C++ 不安全内存操作函数

- Finding ID: `7f783e5ba69d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/request.c:1241`
- Scanner: rule-based-scanner

```text
strcpy(seg_name, thisinfo.name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/request.c:1241 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 84. C/C++ 不安全内存操作函数

- Finding ID: `90bb1d3bce65`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/request.c:2402`
- Scanner: rule-based-scanner

```text
strcat(rnew->filename, "/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/request.c:2402 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 85. C/C++ 不安全内存操作函数

- Finding ID: `912b6443836c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/request.c:2404`
- Scanner: rule-based-scanner

```text
strcat(rnew->uri, "/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/request.c:2404 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 86. C/C++ 不安全内存操作函数

- Finding ID: `fef0f73d54b9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util.c:1034`
- Scanner: rule-based-scanner

```text
new_cfg->getstr = cfg_getstr;
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:1034 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 87. C/C++ 不安全内存操作函数

- Finding ID: `418daf2fafec`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util.c:1046`
- Scanner: rule-based-scanner

```text
apr_status_t (*gets_func) (void *buf, apr_size_t bufsize, void *param),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:1046 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 88. C/C++ 不安全内存操作函数

- Finding ID: `b39684a1ac2b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util.c:1053`
- Scanner: rule-based-scanner

```text
new_cfg->getstr = gets_func;
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:1053 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 89. C/C++ 不安全内存操作函数

- Finding ID: `aab85a1f9344`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util.c:1089`
- Scanner: rule-based-scanner

```text
if (cfp->getstr != NULL) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:1089 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 90. C/C++ 不安全内存操作函数

- Finding ID: `055ca9758128`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util.c:1096`
- Scanner: rule-based-scanner

```text
rc = cfp->getstr(cbuf, cbufsize, cfp->param);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:1096 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 91. C/C++ 不安全内存操作函数

- Finding ID: `3592929c0027`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_filter.c:619`
- Scanner: rule-based-scanner

```text
res = apr_pvsprintf(r->pool, fmt, ap);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_filter.c:619 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 92. C/C++ 不安全内存操作函数

- Finding ID: `b3c90904350c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_regex.c:177`
- Scanner: rule-based-scanner

```text
strcpy(subs+startl+newl, remainder);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_regex.c:177 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 93. C/C++ 不安全内存操作函数

- Finding ID: `b44ff118f729`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:459`
- Scanner: rule-based-scanner

```text
int (*getsfunc) (char *, int, void *),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:459 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 94. C/C++ 不安全内存操作函数

- Finding ID: `088089db2076`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:460`
- Scanner: rule-based-scanner

```text
void *getsfunc_data,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:460 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 95. C/C++ 不安全内存操作函数

- Finding ID: `c7cb4974f301`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:491`
- Scanner: rule-based-scanner

```text
int rv = (*getsfunc) (w, MAX_STRING_LEN - 1, getsfunc_data);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:491 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 96. C/C++ 不安全内存操作函数

- Finding ID: `7776b9c22301`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:606`
- Scanner: rule-based-scanner

```text
while ((*getsfunc)(w, MAX_STRING_LEN - 1, getsfunc_data) > 0) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:606 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 97. C/C++ 不安全内存操作函数

- Finding ID: `a6129b06fde3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:734`
- Scanner: rule-based-scanner

```text
int (*getsfunc) (char *, int, void *),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:734 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 98. C/C++ 不安全内存操作函数

- Finding ID: `26ef07723da0`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:735`
- Scanner: rule-based-scanner

```text
void *getsfunc_data)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:735 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 99. C/C++ 不安全内存操作函数

- Finding ID: `2866c73730ff`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:737`
- Scanner: rule-based-scanner

```text
return ap_scan_script_header_err_core_ex(r, buffer, getsfunc,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:737 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 100. C/C++ 不安全内存操作函数

- Finding ID: `7c7c863694e5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:738`
- Scanner: rule-based-scanner

```text
getsfunc_data,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:738 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 101. C/C++ 不安全内存操作函数

- Finding ID: `08d90d6a54fc`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:742`
- Scanner: rule-based-scanner

```text
static int getsfunc_FILE(char *buf, int len, void *f)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:742 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 102. C/C++ 不安全内存操作函数

- Finding ID: `79b424aceae7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:750`
- Scanner: rule-based-scanner

```text
return ap_scan_script_header_err_core_ex(r, buffer, getsfunc_FILE, f,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:750 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 103. C/C++ 不安全内存操作函数

- Finding ID: `c945c2e5367d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:757`
- Scanner: rule-based-scanner

```text
return ap_scan_script_header_err_core_ex(r, buffer, getsfunc_FILE, f,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:757 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 104. C/C++ 不安全内存操作函数

- Finding ID: `404ab2955d08`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:762`
- Scanner: rule-based-scanner

```text
static int getsfunc_BRIGADE(char *buf, int len, void *arg)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:762 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 105. C/C++ 不安全内存操作函数

- Finding ID: `495fa63edf4c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:812`
- Scanner: rule-based-scanner

```text
return ap_scan_script_header_err_core_ex(r, buffer, getsfunc_BRIGADE, bb,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:812 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 106. C/C++ 不安全内存操作函数

- Finding ID: `aaf773ca86ec`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:821`
- Scanner: rule-based-scanner

```text
return ap_scan_script_header_err_core_ex(r, buffer, getsfunc_BRIGADE, bb,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:821 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 107. C/C++ 不安全内存操作函数

- Finding ID: `df408a7a5953`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:832`
- Scanner: rule-based-scanner

```text
static int getsfunc_STRING(char *w, int len, void *pvastrs)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:832 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 108. C/C++ 不安全内存操作函数

- Finding ID: `a2cd609a23c5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:878`
- Scanner: rule-based-scanner

```text
res = ap_scan_script_header_err_core_ex(r, buffer, getsfunc_STRING,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:878 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 109. C/C++ 不安全内存操作函数

- Finding ID: `6f2779d37952`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `server/util_script.c:899`
- Scanner: rule-based-scanner

```text
res = ap_scan_script_header_err_core_ex(r, buffer, getsfunc_STRING,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:899 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 110. C/C++ 不安全内存操作函数

- Finding ID: `0651a0315e3e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `support/ab.c:1702`
- Scanner: rule-based-scanner

```text
strcpy(respcode, "500");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:1702 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 111. C/C++ 不安全内存操作函数

- Finding ID: `ca5c40c002a3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `support/ab.c:1913`
- Scanner: rule-based-scanner

```text
strcpy(buff, request);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:1913 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 112. C/C++ 不安全内存操作函数

- Finding ID: `b36a7a530817`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `support/htdigest.c:270`
- Scanner: rule-based-scanner

```text
strcpy(l, line);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htdigest.c:270 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 113. C/C++ 不安全内存操作函数

- Finding ID: `d5e033b85b57`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `support/htpasswd.c:425`
- Scanner: rule-based-scanner

```text
strcpy(cp, line);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htpasswd.c:425 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 114. C/C++ 不安全内存操作函数

- Finding ID: `97b53815a6af`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `support/win32/wintty.c:71`
- Scanner: rule-based-scanner

```text
wvsprintf(str, fmt, args);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/win32/wintty.c:71 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 115. C/C++ 不安全内存操作函数

- Finding ID: `eabd80606664`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `support/win32/wintty.c:339`
- Scanner: rule-based-scanner

```text
strcat(str, " - [Finished]");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/win32/wintty.c:339 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 116. Insecure WebSocket Detected. WebSocket Secure (wss) should be used for all WebSocket connections.

- Finding ID: `d9cc7a6e4951`
- Category: CWE-319: Cleartext Transmission of Sensitive Information
- Severity: High
- Confidence: Medium
- Location: `modules/mappers/mod_rewrite.c:611`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.detect-insecure-websocket.detect-insecure-websocket` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.50
- Missing evidence: Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | modules/mappers/mod_rewrite.c:611 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.detect-insecure-websocket.detect-insecure-websocket` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Supported | data-flow-agent | 静态数据流发现输入源进入危险操作：argv(argv)。 |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 117. 整数运算可能溢出

- Finding ID: `bf0072ca4266`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/http_core.h:590`
- Scanner: rule-based-scanner

```text
long limit_xml_body;           /* limit on bytes in XML request msg body */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_core.h:590 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 118. 整数运算可能溢出

- Finding ID: `f2738a5ed405`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/http_core.h:605`
- Scanner: rule-based-scanner

```text
int accept_path_info;        /* forced with AcceptPathInfo */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_core.h:605 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 119. 整数运算可能溢出

- Finding ID: `47900beae6f4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/http_core.h:710`
- Scanner: rule-based-scanner

```text
int redirect_limit; /* maximum number of internal redirects */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_core.h:710 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 120. 整数运算可能溢出

- Finding ID: `37837492ff34`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/http_core.h:711`
- Scanner: rule-based-scanner

```text
int subreq_limit;   /* maximum nesting level of subrequests */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_core.h:711 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 121. 整数运算可能溢出

- Finding ID: `c79ab61b6351`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/http_core.h:950`
- Scanner: rule-based-scanner

```text
int flags; /* for future extensions */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/http_core.h:950 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 122. 整数运算可能溢出

- Finding ID: `1c9dc324ad03`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/scoreboard.h:151`
- Scanner: rule-based-scanner

```text
int bucket;  /* Listener bucket used by this child; this field is DEPRECATED
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/scoreboard.h:151 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 123. 整数运算可能溢出

- Finding ID: `3cde38390a1b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:115`
- Scanner: rule-based-scanner

```text
int port;                           /* Port of the LDAP server */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 124. 整数运算可能溢出

- Finding ID: `6f11c6ca9697`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:121`
- Scanner: rule-based-scanner

```text
int bound;                          /* Flag to indicate whether this connection is bound yet */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:121 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 125. 整数运算可能溢出

- Finding ID: `6afc893c3e92`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:123`
- Scanner: rule-based-scanner

```text
int secure;                         /* SSL/TLS mode of the connection */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:123 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 126. 整数运算可能溢出

- Finding ID: `5cecb03c7dc4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:130`
- Scanner: rule-based-scanner

```text
int keep;                            /* Will this connection be kept when it's unlocked */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:130 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 127. 整数运算可能溢出

- Finding ID: `e405acc08aca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:136`
- Scanner: rule-based-scanner

```text
int must_rebind;                    /* The connection was last bound with other then binddn/bindpw */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:136 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 128. 整数运算可能溢出

- Finding ID: `5fdd5c31c8d5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:157`
- Scanner: rule-based-scanner

```text
long search_cache_ttl;      /* TTL for search cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:157 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 129. 整数运算可能溢出

- Finding ID: `af06f8241b46`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:158`
- Scanner: rule-based-scanner

```text
long search_cache_size;     /* Size (in entries) of search cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:158 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 130. 整数运算可能溢出

- Finding ID: `620f73b9aa23`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:159`
- Scanner: rule-based-scanner

```text
long compare_cache_ttl;     /* TTL for compare cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:159 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 131. 整数运算可能溢出

- Finding ID: `5982afc05375`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:160`
- Scanner: rule-based-scanner

```text
long compare_cache_size;    /* Size (in entries) of compare cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:160 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 132. 整数运算可能溢出

- Finding ID: `8bbc114a542a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:180`
- Scanner: rule-based-scanner

```text
int debug_level;                    /* SDK debug level */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:180 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 133. 整数运算可能溢出

- Finding ID: `272c8170d5d3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/util_ldap.h:182`
- Scanner: rule-based-scanner

```text
int retries;                        /* number of retries for failed bind/search/compare */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/util_ldap.h:182 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 134. 整数运算可能溢出

- Finding ID: `821fe57584be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_auth_digest.c:115`
- Scanner: rule-based-scanner

```text
unsigned long      key;                     /* the key for this entry    */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_auth_digest.c:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 135. 整数运算可能溢出

- Finding ID: `788d02c18bb1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_auth_digest.c:117`
- Scanner: rule-based-scanner

```text
unsigned long      nonce_count;             /* for nonce-count checking  */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_auth_digest.c:117 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 136. 整数运算可能溢出

- Finding ID: `b0d93eec16d4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authn_dbd.c:157`
- Scanner: rule-based-scanner

```text
int j = sizeof(AUTHN_PREFIX)-1; /* string length of "AUTHENTICATE_", excluding the trailing NIL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authn_dbd.c:157 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 137. 整数运算可能溢出

- Finding ID: `f7e1fea7caee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authn_dbd.c:253`
- Scanner: rule-based-scanner

```text
int j = sizeof(AUTHN_PREFIX)-1; /* string length of "AUTHENTICATE_", excluding the trailing NIL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authn_dbd.c:253 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 138. 整数运算可能溢出

- Finding ID: `a08711366c49`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:53`
- Scanner: rule-based-scanner

```text
int port;                       /* Port of the LDAP server */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 139. 整数运算可能溢出

- Finding ID: `64c01df9fe57`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:57`
- Scanner: rule-based-scanner

```text
int scope;                      /* Scope of the search */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 140. 整数运算可能溢出

- Finding ID: `35030289f6f8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:62`
- Scanner: rule-based-scanner

```text
int bind_authoritative;         /* If true, will return errors when bind fails */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 141. 整数运算可能溢出

- Finding ID: `22cb6da7b153`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:64`
- Scanner: rule-based-scanner

```text
int user_is_dn;                 /* If true, r->user is replaced by DN during authn */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 142. 整数运算可能溢出

- Finding ID: `dee513d579a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:66`
- Scanner: rule-based-scanner

```text
int compare_dn_on_server;       /* If true, will use server to do DN compare */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 143. 整数运算可能溢出

- Finding ID: `d11acc8af062`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:68`
- Scanner: rule-based-scanner

```text
int have_ldap_url;              /* Set if we have found an LDAP url */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:68 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 144. 整数运算可能溢出

- Finding ID: `b4dc48d60dc6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:71`
- Scanner: rule-based-scanner

```text
int group_attrib_is_dn;         /* If true, the group attribute is the DN, otherwise,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:71 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 145. 整数运算可能溢出

- Finding ID: `8a1c83d7a018`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:75`
- Scanner: rule-based-scanner

```text
int maxNestingDepth;            /* Maximum recursive nesting depth permitted during subgroup processing. Default: 10 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 146. 整数运算可能溢出

- Finding ID: `66da37caaf58`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:77`
- Scanner: rule-based-scanner

```text
int secure;                     /* True if SSL connections are requested */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 147. 整数运算可能溢出

- Finding ID: `00f28165f3be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:79`
- Scanner: rule-based-scanner

```text
int initial_bind_as_user;               /* true if we should try to bind (to lookup DN) directly with the basic auth username */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 148. 整数运算可能溢出

- Finding ID: `ae32d5624c99`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:82`
- Scanner: rule-based-scanner

```text
int search_as_user;             /* true if authz searches should be done with the users credentials (when we did authn) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 149. 整数运算可能溢出

- Finding ID: `b6eba42efdd6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authnz_ldap.c:83`
- Scanner: rule-based-scanner

```text
int compare_as_user;            /* true if authz compares should be done with the users credentials (when we did authn) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authnz_ldap.c:83 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 150. 整数运算可能溢出

- Finding ID: `b2879754499f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/aaa/mod_authz_user.c:31`
- Scanner: rule-based-scanner

```text
int dummy;  /* just here to stop compiler warnings for now. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/aaa/mod_authz_user.c:31 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 151. 整数运算可能溢出

- Finding ID: `70c6fd00ccf9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/arch/netware/mod_nw_ssl.c:112`
- Scanner: rule-based-scanner

```text
int used;                        /* Only used during restart */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/netware/mod_nw_ssl.c:112 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 152. 整数运算可能溢出

- Finding ID: `1dbb43f447b8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/arch/win32/mod_isapi.h:111`
- Scanner: rule-based-scanner

```text
int          fKeepConn; /* Ignored: used to set keep-alive status,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/arch/win32/mod_isapi.h:111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 153. 整数运算可能溢出

- Finding ID: `a16f668fb356`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/cache/cache_util.h:214`
- Scanner: rule-based-scanner

```text
int fresh;                          /* is the entity fresh? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/cache/cache_util.h:214 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 154. 整数运算可能溢出

- Finding ID: `2174bee25494`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/cache/cache_util.h:218`
- Scanner: rule-based-scanner

```text
int in_checked;                     /* CACHE_SAVE must cache the entity */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/cache/cache_util.h:218 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 155. 整数运算可能溢出

- Finding ID: `33b61a229c40`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/cache/cache_util.h:219`
- Scanner: rule-based-scanner

```text
int block_response;                 /* CACHE_SAVE must block response. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/cache/cache_util.h:219 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 156. 整数运算可能溢出

- Finding ID: `833eeac001e5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/cache/mod_cache_disk.h:75`
- Scanner: rule-based-scanner

```text
int dirlevels;               /* Number of levels of subdirectories */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/cache/mod_cache_disk.h:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 157. 整数运算可能溢出

- Finding ID: `9a28c54674fe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/cache/mod_cache_disk.h:76`
- Scanner: rule-based-scanner

```text
int dirlength;               /* Length of subdirectory names */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/cache/mod_cache_disk.h:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 158. 整数运算可能溢出

- Finding ID: `f30b6d0ae9a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/core/mod_macro.c:552`
- Scanner: rule-based-scanner

```text
int index;                    /* current element */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/core/mod_macro.c:552 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 159. 整数运算可能溢出

- Finding ID: `37c45d2ce5a4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/core/mod_macro.c:553`
- Scanner: rule-based-scanner

```text
int char_index;               /* current char in element */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/core/mod_macro.c:553 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 160. 整数运算可能溢出

- Finding ID: `d6f24b025e96`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/core/mod_macro.c:554`
- Scanner: rule-based-scanner

```text
int length;                   /* cached length of the current line */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/core/mod_macro.c:554 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 161. 整数运算可能溢出

- Finding ID: `b5c343e2a96e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/fs/dbm.c:53`
- Scanner: rule-based-scanner

```text
int version;                /* *minor* version of this db */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/fs/dbm.c:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 162. 整数运算可能溢出

- Finding ID: `30fc670510df`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/fs/dbm.c:57`
- Scanner: rule-based-scanner

```text
int ns_table_dirty;         /* ns_table was modified */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/fs/dbm.c:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 163. 整数运算可能溢出

- Finding ID: `7045fbcfea3f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/fs/lock.c:186`
- Scanner: rule-based-scanner

```text
int opened;                      /* we opened the database */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/fs/lock.c:186 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 164. 整数运算可能溢出

- Finding ID: `078e24a3fcad`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/fs/repos.c:75`
- Scanner: rule-based-scanner

```text
int is_move;                /* is this a MOVE? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/fs/repos.c:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 165. 整数运算可能溢出

- Finding ID: `7b47febfb98f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/lock/locks.c:175`
- Scanner: rule-based-scanner

```text
int opened; /* we opened the database */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/lock/locks.c:175 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 166. 整数运算可能溢出

- Finding ID: `537b1514309e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:122`
- Scanner: rule-based-scanner

```text
int status;                 /* suggested HTTP status (0 for no error) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:122 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 167. 整数运算可能溢出

- Finding ID: `6d55ec76ae3c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:123`
- Scanner: rule-based-scanner

```text
int error_id;               /* DAV-specific error ID */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:123 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 168. 整数运算可能溢出

- Finding ID: `0de0aa8d20ee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:390`
- Scanner: rule-based-scanner

```text
int exists;         /* 0 => null resource */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:390 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 169. 整数运算可能溢出

- Finding ID: `c9ed74e55f90`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:392`
- Scanner: rule-based-scanner

```text
int collection;     /* 0 => file; can be 1 for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:392 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 170. 整数运算可能溢出

- Finding ID: `39ea5df4fa34`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:396`
- Scanner: rule-based-scanner

```text
int versioned;      /* 0 => unversioned; can be 1 for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:396 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 171. 整数运算可能溢出

- Finding ID: `2d1109802785`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:400`
- Scanner: rule-based-scanner

```text
int baselined;      /* 0 => not baselined; can be 1 for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:400 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 172. 整数运算可能溢出

- Finding ID: `168f14271062`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:404`
- Scanner: rule-based-scanner

```text
int working;        /* 0 => not checked out; can be 1 for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:404 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 173. 整数运算可能溢出

- Finding ID: `fa6ed25b8452`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:602`
- Scanner: rule-based-scanner

```text
int count;                  /* counter for "g###" prefixes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:602 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 174. 整数运算可能溢出

- Finding ID: `05f8244a2508`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:854`
- Scanner: rule-based-scanner

```text
int dummy_header;   /* used internally by the lock/etag validation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:854 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 175. 整数运算可能溢出

- Finding ID: `afe3eb7c4c56`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:997`
- Scanner: rule-based-scanner

```text
int ns;             /* provider-local namespace index */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:997 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 176. 整数运算可能溢出

- Finding ID: `e9dc8bd33068`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:1000`
- Scanner: rule-based-scanner

```text
int propid;         /* provider-local property ID */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:1000 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 177. 整数运算可能溢出

- Finding ID: `899c374d21aa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:1002`
- Scanner: rule-based-scanner

```text
int is_writable;    /* is the property writable? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:1002 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 178. 整数运算可能溢出

- Finding ID: `e7348d34f190`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:1302`
- Scanner: rule-based-scanner

```text
int ro;                         /* was it opened readonly? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:1302 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 179. 整数运算可能溢出

- Finding ID: `96a921864ed4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:1358`
- Scanner: rule-based-scanner

```text
int is_locknull;            /* lock establishes a locknull resource */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:1358 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 180. 整数运算可能溢出

- Finding ID: `3a3dae933341`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:1364`
- Scanner: rule-based-scanner

```text
int depth;                  /* depth of the lock */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:1364 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 181. 整数运算可能溢出

- Finding ID: `c16598365de0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:1834`
- Scanner: rule-based-scanner

```text
int skip_root;                  /* for dav_inherit_locks() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:1834 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 182. 整数运算可能溢出

- Finding ID: `0e4f9212c1ff`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:2157`
- Scanner: rule-based-scanner

```text
int resource_versioned;             /* 1 => resource was auto-version-controlled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:2157 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 183. 整数运算可能溢出

- Finding ID: `6b8399c66be9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:2158`
- Scanner: rule-based-scanner

```text
int resource_checkedout;            /* 1 => resource was auto-checked-out */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:2158 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 184. 整数运算可能溢出

- Finding ID: `9e14d020efef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:2159`
- Scanner: rule-based-scanner

```text
int parent_checkedout;              /* 1 => parent was auto-checked-out */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:2159 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 185. 整数运算可能溢出

- Finding ID: `3675434ef000`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/mod_dav.h:2578`
- Scanner: rule-based-scanner

```text
int propid;                          /* live property ID */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/mod_dav.h:2578 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 186. 整数运算可能溢出

- Finding ID: `2df345f385d3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/dav/main/props.c:176`
- Scanner: rule-based-scanner

```text
int deferred;                 /* open of db has been deferred */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/dav/main/props.c:176 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 187. 整数运算可能溢出

- Finding ID: `5605c231116b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_brotli.c:516`
- Scanner: rule-based-scanner

```text
int ratio = (int) (ctx->total_out * 100 / ctx->total_in);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_brotli.c:516 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 188. 整数运算可能溢出

- Finding ID: `67258bc3d441`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_buffer.c:41`
- Scanner: rule-based-scanner

```text
int size_set; /* has the size been set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_buffer.c:41 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 189. 整数运算可能溢出

- Finding ID: `10a5836816a6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_charset_lite.c:88`
- Scanner: rule-based-scanner

```text
int is_sb;              /* single-byte translation? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_charset_lite.c:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 190. 整数运算可能溢出

- Finding ID: `a16d05251156`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_charset_lite.c:93`
- Scanner: rule-based-scanner

```text
int ran;                /* has filter instance run before? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_charset_lite.c:93 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 191. 整数运算可能溢出

- Finding ID: `6b5372d177a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_charset_lite.c:94`
- Scanner: rule-based-scanner

```text
int noop;               /* should we pass brigades through unchanged? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_charset_lite.c:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 192. 整数运算可能溢出

- Finding ID: `5a0bc347e9a6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_reqtimeout.c:44`
- Scanner: rule-based-scanner

```text
int timeout;            /* timeout in secs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_reqtimeout.c:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 193. 整数运算可能溢出

- Finding ID: `3ac4c372e4b4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_reqtimeout.c:45`
- Scanner: rule-based-scanner

```text
int max_timeout;        /* max timeout in secs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_reqtimeout.c:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 194. 整数运算可能溢出

- Finding ID: `22649c06410e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/mod_reqtimeout.c:46`
- Scanner: rule-based-scanner

```text
int min_rate;           /* min rate in bytes/s */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/mod_reqtimeout.c:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 195. 整数运算可能溢出

- Finding ID: `da4939ac913f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/regexp.c:144`
- Scanner: rule-based-scanner

```text
int iflag; /* used for non-ascii characters in brackets */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/regexp.c:144 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 196. 整数运算可能溢出

- Finding ID: `4969be92f0e2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/regexp.c:397`
- Scanner: rule-based-scanner

```text
int epint; /* int value of *ep */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/regexp.c:397 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 197. 整数运算可能溢出

- Finding ID: `e52bd2f3dcd1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/regexp.h:66`
- Scanner: rule-based-scanner

```text
int circf; /* Regular expression starts with ^ */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/regexp.h:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 198. 整数运算可能溢出

- Finding ID: `fc28bdb88c6a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/regexp.h:67`
- Scanner: rule-based-scanner

```text
int nbra; /* braces count */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/regexp.h:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 199. 整数运算可能溢出

- Finding ID: `fe3b88a0fa60`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/sed0.c:929`
- Scanner: rule-based-scanner

```text
int cint; /* integer value of char c */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/sed0.c:929 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 200. 整数运算可能溢出

- Finding ID: `8a6deb736c29`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/filters/sed1.c:219`
- Scanner: rule-based-scanner

```text
unsigned int reqsize = (*gspend - eval->genbuf) + len + 1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/filters/sed1.c:219 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 201. 整数运算可能溢出

- Finding ID: `e0d2d4bd1ae8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/generators/mod_cgid.c:202`
- Scanner: rule-based-scanner

```text
int req_type; /* request type (CGI_REQ, SSI_REQ, etc.) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_cgid.c:202 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 202. 整数运算可能溢出

- Finding ID: `74472fa3f2d0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/generators/mod_cgid.c:203`
- Scanner: rule-based-scanner

```text
unsigned long conn_id; /* connection id; daemon uses this as a hash value
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_cgid.c:203 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 203. 整数运算可能溢出

- Finding ID: `e5ae1baa397a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/generators/mod_cgid.c:216`
- Scanner: rule-based-scanner

```text
int loglevel; /* to stuff in server_rec */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_cgid.c:216 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 204. 整数运算可能溢出

- Finding ID: `501897c420d3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/generators/mod_status.c:324`
- Scanner: rule-based-scanner

```text
int indx = (i * thread_limit) + j;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_status.c:324 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 205. 整数运算可能溢出

- Finding ID: `bc6e08a909e2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/generators/mod_status.c:654`
- Scanner: rule-based-scanner

```text
int indx = (i * thread_limit) + j;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_status.c:654 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 206. 整数运算可能溢出

- Finding ID: `0792db0a376a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/generators/mod_status.c:690`
- Scanner: rule-based-scanner

```text
int indx = (i * thread_limit) + j;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/generators/mod_status.c:690 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 207. 整数运算可能溢出

- Finding ID: `e90ed8ef4440`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http/http_etag.c:47`
- Scanner: rule-based-scanner

```text
int shift = sizeof(apr_uint64_t) * 8 - 4;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http/http_etag.c:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 208. 整数运算可能溢出

- Finding ID: `852535ca3a2f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http/http_filters.c:1179`
- Scanner: rule-based-scanner

```text
long res = -1; /* init to avoid gcc -Wall warning */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http/http_filters.c:1179 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 209. 整数运算可能溢出

- Finding ID: `c2c7df74f0dd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http/http_protocol.c:548`
- Scanner: rule-based-scanner

```text
int not_modified = -1; /* unset by default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http/http_protocol.c:548 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 210. 整数运算可能溢出

- Finding ID: `3d6b17e81255`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http/mod_mime.c:85`
- Scanner: rule-based-scanner

```text
int multimatch;       /* Extensions to include in multiview matching
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http/mod_mime.c:85 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 211. 整数运算可能溢出

- Finding ID: `3a18024fb264`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http/mod_mime.c:88`
- Scanner: rule-based-scanner

```text
int use_path_info;    /* If set to 0, only use filename.
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http/mod_mime.c:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 212. 整数运算可能溢出

- Finding ID: `3cb003e901f9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2.h:97`
- Scanner: rule-based-scanner

```text
int accepted_max;      /* the highest remote stream id was/will be handled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 213. 整数运算可能溢出

- Finding ID: `28551cce2799`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2.h:98`
- Scanner: rule-based-scanner

```text
int completed_max;     /* the highest remote stream completed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:98 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 214. 整数运算可能溢出

- Finding ID: `2f88d35d867e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2.h:99`
- Scanner: rule-based-scanner

```text
int emitted_count;     /* the number of local streams sent */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:99 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 215. 整数运算可能溢出

- Finding ID: `baadb22b0fc6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2.h:100`
- Scanner: rule-based-scanner

```text
int emitted_max;       /* the highest local stream id sent */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:100 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 216. 整数运算可能溢出

- Finding ID: `fe243a6c2b40`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2.h:101`
- Scanner: rule-based-scanner

```text
int error;             /* the last session error encountered */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:101 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 217. 整数运算可能溢出

- Finding ID: `6f024d177fba`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2.h:144`
- Scanner: rule-based-scanner

```text
int http_status;            /* Store a possible HTTP status code that gets
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2.h:144 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 218. 整数运算可能溢出

- Finding ID: `0973e0803ce7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:57`
- Scanner: rule-based-scanner

```text
int h2_max_streams;           /* max concurrent # streams (http2) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 219. 整数运算可能溢出

- Finding ID: `ab8cd190448d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:58`
- Scanner: rule-based-scanner

```text
int h2_window_size;           /* stream window size (http2) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:58 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 220. 整数运算可能溢出

- Finding ID: `83d852b0e5d2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:59`
- Scanner: rule-based-scanner

```text
int min_workers;              /* min # of worker threads/child */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:59 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 221. 整数运算可能溢出

- Finding ID: `bcdc80efa9ab`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:60`
- Scanner: rule-based-scanner

```text
int max_workers;              /* max # of worker threads/child */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 222. 整数运算可能溢出

- Finding ID: `08ccda48d425`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:61`
- Scanner: rule-based-scanner

```text
int max_worker_idle_secs;     /* max # of idle seconds for worker */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 223. 整数运算可能溢出

- Finding ID: `bbaa6e9d9df4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:62`
- Scanner: rule-based-scanner

```text
int stream_max_mem_size;      /* max # bytes held in memory/stream */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 224. 整数运算可能溢出

- Finding ID: `9c8f4f830d80`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:64`
- Scanner: rule-based-scanner

```text
int alt_svc_max_age;          /* seconds clients can rely on alt-svc info*/
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 225. 整数运算可能溢出

- Finding ID: `ad02c3be4c4d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:65`
- Scanner: rule-based-scanner

```text
int serialize_headers;        /* Use serialized HTTP/1.1 headers for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 226. 整数运算可能溢出

- Finding ID: `b4c6969eea31`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:67`
- Scanner: rule-based-scanner

```text
int h2_direct;                /* if mod_h2 is active directly */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 227. 整数运算可能溢出

- Finding ID: `0b7b5a814619`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:68`
- Scanner: rule-based-scanner

```text
int modern_tls_only;          /* Accept only modern TLS in HTTP/2 connections */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:68 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 228. 整数运算可能溢出

- Finding ID: `25c69f20a215`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:69`
- Scanner: rule-based-scanner

```text
int h2_upgrade;               /* Allow HTTP/1 upgrade to h2/h2c */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 229. 整数运算可能溢出

- Finding ID: `6600b6dbf18d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:71`
- Scanner: rule-based-scanner

```text
int tls_cooldown_secs;        /* Seconds of idle time before going back to small TLS records */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:71 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 230. 整数运算可能溢出

- Finding ID: `dcca47c354a1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:72`
- Scanner: rule-based-scanner

```text
int h2_push;                  /* if HTTP/2 server push is enabled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 231. 整数运算可能溢出

- Finding ID: `310862c1571a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:76`
- Scanner: rule-based-scanner

```text
int copy_files;               /* if files shall be copied vs setaside on output */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 232. 整数运算可能溢出

- Finding ID: `0b122ded01c6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:78`
- Scanner: rule-based-scanner

```text
int early_hints;              /* support status code 103 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:78 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 233. 整数运算可能溢出

- Finding ID: `93326204de98`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:87`
- Scanner: rule-based-scanner

```text
int alt_svc_max_age;          /* seconds clients can rely on alt-svc info*/
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:87 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 234. 整数运算可能溢出

- Finding ID: `5b7ece0902a6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:88`
- Scanner: rule-based-scanner

```text
int h2_upgrade;               /* Allow HTTP/1 upgrade to h2/h2c */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 235. 整数运算可能溢出

- Finding ID: `0a3a866398b6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:89`
- Scanner: rule-based-scanner

```text
int h2_push;                  /* if HTTP/2 server push is enabled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:89 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 236. 整数运算可能溢出

- Finding ID: `52414d0d91f6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_config.c:91`
- Scanner: rule-based-scanner

```text
int early_hints;              /* support status code 103 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_config.c:91 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 237. 整数运算可能溢出

- Finding ID: `a02fef0004ba`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_mplx.h:65`
- Scanner: rule-based-scanner

```text
unsigned int is_registered;     /* is registered at h2_workers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_mplx.h:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 238. 整数运算可能溢出

- Finding ID: `5e698c4b1e75`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_mplx.h:76`
- Scanner: rule-based-scanner

```text
int max_streams;        /* max # of concurrent streams */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_mplx.h:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 239. 整数运算可能溢出

- Finding ID: `7ab5f4bdeadc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_mplx.h:77`
- Scanner: rule-based-scanner

```text
int max_stream_started; /* highest stream id that started processing */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_mplx.h:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 240. 整数运算可能溢出

- Finding ID: `edfab8256270`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_mplx.h:79`
- Scanner: rule-based-scanner

```text
int limit_active;       /* current limit on active tasks, dynamic */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_mplx.h:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 241. 整数运算可能溢出

- Finding ID: `76376118949e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_mplx.h:80`
- Scanner: rule-based-scanner

```text
int max_active;         /* max, hard limit # of active tasks in a process */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_mplx.h:80 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 242. 整数运算可能溢出

- Finding ID: `174f8628899e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_mplx.h:84`
- Scanner: rule-based-scanner

```text
int irritations_since; /* irritations (>0) or happy events (<0) since last mood change */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_mplx.h:84 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 243. 整数运算可能溢出

- Finding ID: `4080cd3006a3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_proxy_session.h:96`
- Scanner: rule-based-scanner

```text
int last_stream_id;     /* last stream id processed by backend, or 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_proxy_session.h:96 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 244. 整数运算可能溢出

- Finding ID: `d562de10c88d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_push.h:82`
- Scanner: rule-based-scanner

```text
int         NMax; /* Maximum for N, should size change be necessary */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_push.h:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 245. 整数运算可能溢出

- Finding ID: `903e135e09ca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_push.h:83`
- Scanner: rule-based-scanner

```text
int         N;    /* Current maximum number of entries, power of 2 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_push.h:83 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 246. 整数运算可能溢出

- Finding ID: `7ec02cb8dd66`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_push.h:85`
- Scanner: rule-based-scanner

```text
unsigned int         mask_bits; /* number of relevant bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_push.h:85 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 247. 整数运算可能溢出

- Finding ID: `7b79856163b2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.c:2093`
- Scanner: rule-based-scanner

```text
static const int MAX_WAIT_MICROS = 200 * 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.c:2093 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 248. 整数运算可能溢出

- Finding ID: `fb963ffa17c8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:77`
- Scanner: rule-based-scanner

```text
long id;                        /* identifier of this session, unique
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 249. 整数运算可能溢出

- Finding ID: `89fd2ce7945e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:88`
- Scanner: rule-based-scanner

```text
int padding_max;                /* max number of padding bytes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 250. 整数运算可能溢出

- Finding ID: `69ffc325d180`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:89`
- Scanner: rule-based-scanner

```text
int padding_always;             /* padding has precedence over I/O optimizations */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:89 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 251. 整数运算可能溢出

- Finding ID: `0f20598fe260`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:106`
- Scanner: rule-based-scanner

```text
int open_streams;               /* number of client streams open */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 252. 整数运算可能溢出

- Finding ID: `27abd26916c3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:107`
- Scanner: rule-based-scanner

```text
int unsent_submits;             /* number of submitted, but not yet written responses. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 253. 整数运算可能溢出

- Finding ID: `556c7b3f669c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:108`
- Scanner: rule-based-scanner

```text
int unsent_promises;            /* number of submitted, but not yet written push promises */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:108 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 254. 整数运算可能溢出

- Finding ID: `da281fae55a4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:110`
- Scanner: rule-based-scanner

```text
int responses_submitted;        /* number of http/2 responses submitted */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:110 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 255. 整数运算可能溢出

- Finding ID: `e240026de33f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:111`
- Scanner: rule-based-scanner

```text
int streams_reset;              /* number of http/2 streams reset by client */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 256. 整数运算可能溢出

- Finding ID: `d6ac609dfeee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:112`
- Scanner: rule-based-scanner

```text
int pushes_promised;            /* number of http/2 push promises submitted */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:112 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 257. 整数运算可能溢出

- Finding ID: `a040a7222536`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:113`
- Scanner: rule-based-scanner

```text
int pushes_submitted;           /* number of http/2 pushed responses submitted */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:113 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 258. 整数运算可能溢出

- Finding ID: `41395a90fc25`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:114`
- Scanner: rule-based-scanner

```text
int pushes_reset;               /* number of http/2 pushed reset by client */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:114 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 259. 整数运算可能溢出

- Finding ID: `a17dbf6c698a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_session.h:131`
- Scanner: rule-based-scanner

```text
int last_status_code;           /* the one already reported */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_session.h:131 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 260. 整数运算可能溢出

- Finding ID: `79964c071449`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.c:1101`
- Scanner: rule-based-scanner

```text
int thigh = win * 8/10;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.c:1101 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 261. 整数运算可能溢出

- Finding ID: `1771a0d53c67`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.c:1102`
- Scanner: rule-based-scanner

```text
int tlow = win * 2/10;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.c:1102 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 262. 整数运算可能溢出

- Finding ID: `4ed06c41a19d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.c:1103`
- Scanner: rule-based-scanner

```text
const int win_max = 2*1024*1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.c:1103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 263. 整数运算可能溢出

- Finding ID: `06372206b427`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.c:1104`
- Scanner: rule-based-scanner

```text
const int win_min = 32*1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.c:1104 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 264. 整数运算可能溢出

- Finding ID: `924fa301ecd9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.h:66`
- Scanner: rule-based-scanner

```text
int id;                     /* http2 stream identifier */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.h:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 265. 整数运算可能溢出

- Finding ID: `2edd0ed83428`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.h:67`
- Scanner: rule-based-scanner

```text
int initiated_on;           /* initiating stream id (PUSH) or 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.h:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 266. 整数运算可能溢出

- Finding ID: `cbb4f50c21e7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.h:77`
- Scanner: rule-based-scanner

```text
int request_headers_added;  /* number of request headers added */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.h:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 267. 整数运算可能溢出

- Finding ID: `06e957ad754c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.h:88`
- Scanner: rule-based-scanner

```text
int rst_error;              /* stream error for RST_STREAM */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.h:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 268. 整数运算可能溢出

- Finding ID: `d47f22cb2b47`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_stream.h:94`
- Scanner: rule-based-scanner

```text
unsigned int push_policy;   /* which push policy to use for this request */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_stream.h:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 269. 整数运算可能溢出

- Finding ID: `cd39acbd2398`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_task.h:60`
- Scanner: rule-based-scanner

```text
int rst_error;                   /* h2 related stream abort error */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_task.h:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 270. 整数运算可能溢出

- Finding ID: `3b0bb369a4cc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_task.h:86`
- Scanner: rule-based-scanner

```text
int worker_done;                 /* h2_worker finished */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_task.h:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 271. 整数运算可能溢出

- Finding ID: `5f2dd75a4b7b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_task.h:87`
- Scanner: rule-based-scanner

```text
int done_done;                   /* task_done has been handled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_task.h:87 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 272. 整数运算可能溢出

- Finding ID: `dcb7f2c8cb71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/h2_util.c:1166`
- Scanner: rule-based-scanner

```text
int files_allowed = pfile_buckets_allowed? (int)*pfile_buckets_allowed : 0;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/h2_util.c:1166 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 273. 整数运算可能溢出

- Finding ID: `78072184fc93`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/mod_proxy_http2.c:70`
- Scanner: rule-based-scanner

```text
int r_done;                /* request was processed, not necessarily successfully */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/mod_proxy_http2.c:70 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 274. 整数运算可能溢出

- Finding ID: `dd583d75ff32`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/http2/mod_proxy_http2.c:71`
- Scanner: rule-based-scanner

```text
int r_may_retry;           /* request may be retried */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/http2/mod_proxy_http2.c:71 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 275. 整数运算可能溢出

- Finding ID: `561465cec0b6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:44`
- Scanner: rule-based-scanner

```text
unsigned long size;                 /* Size of cache array */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 276. 整数运算可能溢出

- Finding ID: `bca7a045da05`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:45`
- Scanner: rule-based-scanner

```text
unsigned long maxentries;           /* Maximum number of cache entries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 277. 整数运算可能溢出

- Finding ID: `fac3335c354c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:46`
- Scanner: rule-based-scanner

```text
unsigned long numentries;           /* Current number of cache entries */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 278. 整数运算可能溢出

- Finding ID: `c87bbcc59857`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:47`
- Scanner: rule-based-scanner

```text
unsigned long fullmark;             /* Used to keep track of when cache becomes 3/4 full */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 279. 整数运算可能溢出

- Finding ID: `d2f70f98d58c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:49`
- Scanner: rule-based-scanner

```text
unsigned long ttl;                  /* Time to live for items in cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 280. 整数运算可能溢出

- Finding ID: `e314ccbbee37`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:57`
- Scanner: rule-based-scanner

```text
unsigned long numpurges;    /* No. of times the cache has been purged */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 281. 整数运算可能溢出

- Finding ID: `a5d05f4cabc8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:60`
- Scanner: rule-based-scanner

```text
unsigned long npurged;      /* Number of elements purged in last purge. This is not
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 282. 整数运算可能溢出

- Finding ID: `af136094acc3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:64`
- Scanner: rule-based-scanner

```text
unsigned long fetches;      /* Number of fetches */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 283. 整数运算可能溢出

- Finding ID: `ce094db4dade`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:65`
- Scanner: rule-based-scanner

```text
unsigned long hits;         /* Number of cache hits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 284. 整数运算可能溢出

- Finding ID: `bc5519893684`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:66`
- Scanner: rule-based-scanner

```text
unsigned long inserts;      /* Number of inserts */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 285. 整数运算可能溢出

- Finding ID: `6f5b2e5340ed`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:67`
- Scanner: rule-based-scanner

```text
unsigned long removes;      /* Number of removes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 286. 整数运算可能溢出

- Finding ID: `cd8fc6a41e82`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:120`
- Scanner: rule-based-scanner

```text
int        numvals;         /* Number of queried attributes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:120 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 287. 整数运算可能溢出

- Finding ID: `5fc0ddc2a52d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ldap/util_ldap_cache.h:133`
- Scanner: rule-based-scanner

```text
int sgl_processed;      /* 0 if no sgl processing yet. 1 if sgl has been processed (even if SGL is NULL). Saves repeat work on leaves. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ldap/util_ldap_cache.h:133 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 288. 整数运算可能溢出

- Finding ID: `a90abb82c8bd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/loggers/mod_log_config.c:204`
- Scanner: rule-based-scanner

```text
static int buffered_logs = 0; /* default unbuffered */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/loggers/mod_log_config.c:204 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 289. 整数运算可能溢出

- Finding ID: `5945550052a6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/loggers/mod_log_config.c:847`
- Scanner: rule-based-scanner

```text
int tid = 0; /* APR will format "0" anyway but an arg is needed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/loggers/mod_log_config.c:847 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 290. 整数运算可能溢出

- Finding ID: `70c6e985455b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/lua/lua_vmprep.h:104`
- Scanner: rule-based-scanner

```text
int         direction; /* AP_LUA_FILTER_INPUT | AP_LUA_FILTER_OUTPUT */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/lua/lua_vmprep.h:104 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 291. 整数运算可能溢出

- Finding ID: `393d60e16659`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_actions.c:55`
- Scanner: rule-based-scanner

```text
int configured;  /* True if Action or Script has been
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_actions.c:55 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 292. 整数运算可能溢出

- Finding ID: `e1d3d8d03f07`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_actions.c:189`
- Scanner: rule-based-scanner

```text
int virtual = (*t++ == '0' ? 0 : 1);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_actions.c:189 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 293. 整数运算可能溢出

- Finding ID: `932e63e272fe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_alias.c:45`
- Scanner: rule-based-scanner

```text
int redir_status;                /* 301, 302, 303, 410, etc */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_alias.c:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 294. 整数运算可能溢出

- Finding ID: `e86ec944a388`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_alias.c:60`
- Scanner: rule-based-scanner

```text
int redirect_status;                /* 301, 302, 303, 410, etc */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_alias.c:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 295. 整数运算可能溢出

- Finding ID: `545d01a53874`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:230`
- Scanner: rule-based-scanner

```text
int lang_index;             /* Index into LanguagePriority list */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:230 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 296. 整数运算可能溢出

- Finding ID: `6a0ff3bf713c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:231`
- Scanner: rule-based-scanner

```text
int is_pseudo_html;         /* text/html, *or* the INCLUDES_MAGIC_TYPEs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:231 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 297. 整数运算可能溢出

- Finding ID: `0ae21b8d0920`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:251`
- Scanner: rule-based-scanner

```text
int accept_q;               /* 1 if an Accept item has a q= param */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:251 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 298. 整数运算可能溢出

- Finding ID: `ddd410084c31`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:264`
- Scanner: rule-based-scanner

```text
int count_multiviews_variants;    /* number of variants found on disk */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:264 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 299. 整数运算可能溢出

- Finding ID: `a2730b5471c8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:266`
- Scanner: rule-based-scanner

```text
int is_transparent;       /* 1 if this resource is trans. negotiable */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:266 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 300. 整数运算可能溢出

- Finding ID: `ae4dddda9e19`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:268`
- Scanner: rule-based-scanner

```text
int dont_fiddle_headers;  /* 1 if we may not fiddle with accept hdrs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:268 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 301. 整数运算可能溢出

- Finding ID: `48bd05b70cb9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:269`
- Scanner: rule-based-scanner

```text
int ua_supports_trans;    /* 1 if ua supports trans negotiation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:269 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 302. 整数运算可能溢出

- Finding ID: `c6faa2d8ef50`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:270`
- Scanner: rule-based-scanner

```text
int send_alternates;      /* 1 if we want to send an Alternates header */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:270 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 303. 整数运算可能溢出

- Finding ID: `b21aab932ac6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:271`
- Scanner: rule-based-scanner

```text
int may_choose;           /* 1 if we may choose a variant for the client */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:271 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 304. 整数运算可能溢出

- Finding ID: `a75ab3c3994b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:272`
- Scanner: rule-based-scanner

```text
int use_rvsa;             /* 1 if we must use RVSA/1.0 negotiation algo */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:272 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 305. 整数运算可能溢出

- Finding ID: `dec52a262515`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:2446`
- Scanner: rule-based-scanner

```text
int max_vlist_array = (neg->avail_vars->nelts * 21);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:2446 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 306. 整数运算可能溢出

- Finding ID: `27a8278e39d0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:2622`
- Scanner: rule-based-scanner

```text
int max_vlist_array = (neg->avail_vars->nelts * 15) + 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:2622 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 307. 整数运算可能溢出

- Finding ID: `981abf3301ac`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_negotiation.c:2812`
- Scanner: rule-based-scanner

```text
int alg_result;              /* result of variant selection algorithm */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_negotiation.c:2812 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 308. 整数运算可能溢出

- Finding ID: `34ad613936dc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:257`
- Scanner: rule-based-scanner

```text
int   type;                    /* the type of the map                 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:257 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 309. 整数运算可能溢出

- Finding ID: `5b18ea608467`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:299`
- Scanner: rule-based-scanner

```text
int             flags;   /* Flags which control the match */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:299 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 310. 整数运算可能溢出

- Finding ID: `e8009c51cd23`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:301`
- Scanner: rule-based-scanner

```text
int             pskip;   /* back-index to display pattern */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:301 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 311. 整数运算可能溢出

- Finding ID: `34299ec8d476`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:315`
- Scanner: rule-based-scanner

```text
int        flags;                /* Flags which control the substitution  */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:315 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 312. 整数运算可能溢出

- Finding ID: `5acff72e898b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:318`
- Scanner: rule-based-scanner

```text
int        forced_responsecode;  /* forced HTTP response status           */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:318 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 313. 整数运算可能溢出

- Finding ID: `3ed12adc2154`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:321`
- Scanner: rule-based-scanner

```text
int        skip;                 /* number of next rules to skip          */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:321 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 314. 整数运算可能溢出

- Finding ID: `255ce3b35743`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:322`
- Scanner: rule-based-scanner

```text
int        maxrounds;            /* limit on number of loops with N flag  */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:322 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 315. 整数运算可能溢出

- Finding ID: `72afcdd09f76`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:327`
- Scanner: rule-based-scanner

```text
int           state;              /* the RewriteEngine state            */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:327 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 316. 整数运算可能溢出

- Finding ID: `01ee42f42294`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:328`
- Scanner: rule-based-scanner

```text
int           options;            /* the RewriteOption state            */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:328 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 317. 整数运算可能溢出

- Finding ID: `f47dce43a2e4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:338`
- Scanner: rule-based-scanner

```text
int           state;              /* the RewriteEngine state           */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:338 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 318. 整数运算可能溢出

- Finding ID: `ea7de7d2aade`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/mappers/mod_rewrite.c:339`
- Scanner: rule-based-scanner

```text
int           options;            /* the RewriteOption state           */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/mappers/mod_rewrite.c:339 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 319. 整数运算可能溢出

- Finding ID: `f1b8290a09cc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md.h:84`
- Scanner: rule-based-scanner

```text
int renew_mode;                 /* mode of obtaining credentials */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md.h:84 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 320. 整数运算可能溢出

- Finding ID: `92038ec3f0bd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md.h:86`
- Scanner: rule-based-scanner

```text
int must_staple;                /* certificates should set the OCSP Must Staple extension */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md.h:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 321. 整数运算可能溢出

- Finding ID: `8b4b5a2f7e03`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md.h:101`
- Scanner: rule-based-scanner

```text
int stapling;                   /* if OCSP stapling is enabled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md.h:101 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 322. 整数运算可能溢出

- Finding ID: `8102812cd748`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md.h:103`
- Scanner: rule-based-scanner

```text
int watched;               /* if certificate is supervised (renew or expiration warning) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md.h:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 323. 整数运算可能溢出

- Finding ID: `ff735a39bedb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md.h:106`
- Scanner: rule-based-scanner

```text
unsigned defn_line_number;      /* line number of definition */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md.h:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 324. 整数运算可能溢出

- Finding ID: `ce58d0054af4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_acme.c:48`
- Scanner: rule-based-scanner

```text
int input_related; /* if error indicates wrong input value */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_acme.c:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 325. 整数运算可能溢出

- Finding ID: `02524966b964`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_acme.h:106`
- Scanner: rule-based-scanner

```text
int version;                    /* as detected from the server */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_acme.h:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 326. 整数运算可能溢出

- Finding ID: `0c24752750bc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_acme.h:247`
- Scanner: rule-based-scanner

```text
int max_retries;               /* how often this might be retried */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_acme.h:247 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 327. 整数运算可能溢出

- Finding ID: `19233bed7752`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_curl.c:107`
- Scanner: rule-based-scanner

```text
size_t blen = len * nmemb;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_curl.c:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 328. 整数运算可能溢出

- Finding ID: `336bca44e964`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_ocsp.c:79`
- Scanner: rule-based-scanner

```text
int errors;               /* consecutive failed attempts */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_ocsp.c:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 329. 整数运算可能溢出

- Finding ID: `699436bcdf15`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_status.h:60`
- Scanner: rule-based-scanner

```text
int finished;          /* true iff the job finished successfully */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_status.h:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 330. 整数运算可能溢出

- Finding ID: `72e13a82cf30`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_status.h:61`
- Scanner: rule-based-scanner

```text
int notified;          /* true iff notifications were handled successfully */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_status.h:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 331. 整数运算可能溢出

- Finding ID: `56df2531c389`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_status.h:62`
- Scanner: rule-based-scanner

```text
int notified_renewed;  /* true iff a 'renewed' notification was handled successfully */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_status.h:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 332. 整数运算可能溢出

- Finding ID: `0d0c50ec2e8a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_status.h:64`
- Scanner: rule-based-scanner

```text
int error_runs;        /* Number of errored runs of an unfinished job */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_status.h:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 333. 整数运算可能溢出

- Finding ID: `c6a2d0946aaa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_status.h:65`
- Scanner: rule-based-scanner

```text
int fatal_error;       /* a fatal error is remedied by retrying */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_status.h:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 334. 整数运算可能溢出

- Finding ID: `359591c6c528`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_time.c:279`
- Scanner: rule-based-scanner

```text
int percent = (int)(((long)apr_time_sec(ts->len)) * 100L
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_time.c:279 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 335. 整数运算可能溢出

- Finding ID: `0c1570317033`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/md_time.c:293`
- Scanner: rule-based-scanner

```text
int percent = (int)(((long)apr_time_sec(ts->len)) * 100L
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/md_time.c:293 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 336. 整数运算可能溢出

- Finding ID: `e65e47dc7b0a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:53`
- Scanner: rule-based-scanner

```text
int local_80;                      /* On which port http:80 arrives */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 337. 整数运算可能溢出

- Finding ID: `d2dbb450558b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:54`
- Scanner: rule-based-scanner

```text
int local_443;                     /* On which port https:443 arrives */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:54 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 338. 整数运算可能溢出

- Finding ID: `c4f211e1681a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:55`
- Scanner: rule-based-scanner

```text
int can_http;                      /* Does someone listen to the local port 80 equivalent? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:55 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 339. 整数运算可能溢出

- Finding ID: `5c8a87ec556f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:56`
- Scanner: rule-based-scanner

```text
int can_https;                     /* Does someone listen to the local port 443 equivalent? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 340. 整数运算可能溢出

- Finding ID: `d637614debbb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:57`
- Scanner: rule-based-scanner

```text
int manage_base_server;            /* If base server outside vhost may be managed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 341. 整数运算可能溢出

- Finding ID: `9e3b6a0c7ae7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:58`
- Scanner: rule-based-scanner

```text
int hsts_max_age;                  /* max-age of HSTS (rfc6797) header */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:58 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 342. 整数运算可能溢出

- Finding ID: `48f3590b8c9c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:67`
- Scanner: rule-based-scanner

```text
int server_status_enabled;         /* if module should add to server-status handler */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 343. 整数运算可能溢出

- Finding ID: `13df73c801d5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:68`
- Scanner: rule-based-scanner

```text
int certificate_status_enabled;    /* if module should expose /.httpd/certificate-status */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:68 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 344. 整数运算可能溢出

- Finding ID: `740d0b8fe7ca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:83`
- Scanner: rule-based-scanner

```text
int renew_mode;                    /* mode of obtaining credentials */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:83 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 345. 整数运算可能溢出

- Finding ID: `c623b6e13f7d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:84`
- Scanner: rule-based-scanner

```text
int must_staple;                   /* certificates should set the OCSP Must Staple extension */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:84 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 346. 整数运算可能溢出

- Finding ID: `612f4b81726a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:95`
- Scanner: rule-based-scanner

```text
int stapling;                      /* OCSP stapling enabled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:95 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 347. 整数运算可能溢出

- Finding ID: `0f2481937c7a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:96`
- Scanner: rule-based-scanner

```text
int staple_others;                 /* Provide OCSP stapling for non-MD certificates */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:96 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 348. 整数运算可能溢出

- Finding ID: `1f13289aeef3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/md/mod_md_config.h:100`
- Scanner: rule-based-scanner

```text
int is_ssl;                        /* SSLEngine is enabled here */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/md/mod_md_config.h:100 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 349. 整数运算可能溢出

- Finding ID: `6bb29450935b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/metadata/mod_mime_magic.c:130`
- Scanner: rule-based-scanner

```text
int lineno;             /* line number from magic file */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_mime_magic.c:130 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 350. 整数运算可能溢出

- Finding ID: `210eb8b8f10c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/metadata/mod_mime_magic.c:138`
- Scanner: rule-based-scanner

```text
long offset;        /* offset from indirection */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_mime_magic.c:138 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 351. 整数运算可能溢出

- Finding ID: `b36b93aab698`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/metadata/mod_mime_magic.c:140`
- Scanner: rule-based-scanner

```text
long offset;            /* offset to magic number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_mime_magic.c:140 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 352. 整数运算可能溢出

- Finding ID: `dc521bfa0a79`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/metadata/mod_mime_magic.c:163`
- Scanner: rule-based-scanner

```text
unsigned long mask;        /* mask before comparison with value */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_mime_magic.c:163 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 353. 整数运算可能溢出

- Finding ID: `2141e3ccc359`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/metadata/mod_setenvif.c:115`
- Scanner: rule-based-scanner

```text
int icase;                  /* ignoring case? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/metadata/mod_setenvif.c:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 354. 整数运算可能溢出

- Finding ID: `0faace185b5e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:120`
- Scanner: rule-based-scanner

```text
int use_regex;          /* simple boolean. True if we have a regex pattern */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:120 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 355. 整数运算可能溢出

- Finding ID: `2124f791ea8a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:162`
- Scanner: rule-based-scanner

```text
int req;                /* true if proxy requests are enabled */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:162 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 356. 整数运算可能溢出

- Finding ID: `9c0dcb6da41a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:163`
- Scanner: rule-based-scanner

```text
int max_balancers;      /* maximum number of allowed balancers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:163 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 357. 整数运算可能溢出

- Finding ID: `bda8785273e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:164`
- Scanner: rule-based-scanner

```text
int bgrowth;            /* number of post-config balancers can added */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:164 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 358. 整数运算可能溢出

- Finding ID: `3bfd76deb1e9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:291`
- Scanner: rule-based-scanner

```text
int content_length; /* length of the content */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:291 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 359. 整数运算可能溢出

- Finding ID: `7a023dcb2787`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:416`
- Scanner: rule-based-scanner

```text
int             lbset;      /* load balancer cluster set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:416 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 360. 整数运算可能溢出

- Finding ID: `b84ebaa6f7d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:417`
- Scanner: rule-based-scanner

```text
int             retries;    /* number of retries on this worker */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:417 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 361. 整数运算可能溢出

- Finding ID: `0fe8eda7afca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:418`
- Scanner: rule-based-scanner

```text
int             lbstatus;   /* Current lbstatus */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:418 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 362. 整数运算可能溢出

- Finding ID: `8d92aa97fbc1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:419`
- Scanner: rule-based-scanner

```text
int             lbfactor;   /* dynamic lbfactor */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:419 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 363. 整数运算可能溢出

- Finding ID: `62bd3483484d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:420`
- Scanner: rule-based-scanner

```text
int             min;        /* Desired minimum number of available connections */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:420 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 364. 整数运算可能溢出

- Finding ID: `ac39f08d13d1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:421`
- Scanner: rule-based-scanner

```text
int             smax;       /* Soft maximum on the total number of connections */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:421 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 365. 整数运算可能溢出

- Finding ID: `55cd1188c136`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:422`
- Scanner: rule-based-scanner

```text
int             hmax;       /* Hard maximum on the total number of connections */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:422 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 366. 整数运算可能溢出

- Finding ID: `98b2b08b9424`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:423`
- Scanner: rule-based-scanner

```text
int             flush_wait; /* poll wait time in microseconds if flush_auto */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:423 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 367. 整数运算可能溢出

- Finding ID: `3cb4b15cf8fd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:424`
- Scanner: rule-based-scanner

```text
int             index;      /* shm array index */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:424 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 368. 整数运算可能溢出

- Finding ID: `958abb512a36`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:426`
- Scanner: rule-based-scanner

```text
unsigned int    status;     /* worker status bitfield */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:426 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 369. 整数运算可能溢出

- Finding ID: `b1ae5d7f1527`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:465`
- Scanner: rule-based-scanner

```text
int             passes;     /* number of successes for check to pass */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:465 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 370. 整数运算可能溢出

- Finding ID: `336145e48961`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:466`
- Scanner: rule-based-scanner

```text
int             pcount;     /* current count of passes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:466 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 371. 整数运算可能溢出

- Finding ID: `219a8f40fffb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:467`
- Scanner: rule-based-scanner

```text
int             fails;      /* number of failures for check to fail */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:467 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 372. 整数运算可能溢出

- Finding ID: `b6b05922c4bb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:468`
- Scanner: rule-based-scanner

```text
int             fcount;     /* current count of failures */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:468 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 373. 整数运算可能溢出

- Finding ID: `581933290357`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:483`
- Scanner: rule-based-scanner

```text
unsigned int local_status;  /* status of per-process worker */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:483 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 374. 整数运算可能溢出

- Finding ID: `40b89938b320`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:516`
- Scanner: rule-based-scanner

```text
int             max_attempts;     /* Number of attempts before failing */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:516 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 375. 整数运算可能溢出

- Finding ID: `e8b4c2c36b5f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:517`
- Scanner: rule-based-scanner

```text
int             index;      /* shm array index */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:517 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 376. 整数运算可能溢出

- Finding ID: `59543891c405`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:542`
- Scanner: rule-based-scanner

```text
int growth;                   /* number of post-config workers can added */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:542 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 377. 整数运算可能溢出

- Finding ID: `94cf22132219`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:543`
- Scanner: rule-based-scanner

```text
int max_workers;              /* maximum number of allowed workers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:543 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 378. 整数运算可能溢出

- Finding ID: `76be8924244f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy.h:554`
- Scanner: rule-based-scanner

```text
int failontimeout;           /* Whether to mark a member in Err if IO timeout occurs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy.h:554 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 379. 整数运算可能溢出

- Finding ID: `08fe216b792d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/mod_proxy_http.c:1008`
- Scanner: rule-based-scanner

```text
int interim_response = 0; /* non-zero whilst interim 1xx responses
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/mod_proxy_http.c:1008 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 380. 整数运算可能溢出

- Finding ID: `e5b92ea1019d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/proxy/proxy_util.c:54`
- Scanner: rule-based-scanner

```text
int          use_http_connect; /* Use SSL Tunneling via HTTP CONNECT */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/proxy/proxy_util.c:54 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 381. 整数运算可能溢出

- Finding ID: `a2ea59c8f7a3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.c:58`
- Scanner: rule-based-scanner

```text
int included = 1;                /* defaults to included */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.c:58 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 382. 整数运算可能溢出

- Finding ID: `adb70b14084e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:91`
- Scanner: rule-based-scanner

```text
long maxage;                  /* if > 0, the maxage of the session, from
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:91 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 383. 整数运算可能溢出

- Finding ID: `baa3247b46e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:93`
- Scanner: rule-based-scanner

```text
int dirty;                    /* dirty flag */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:93 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 384. 整数运算可能溢出

- Finding ID: `87b3633b21e1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:94`
- Scanner: rule-based-scanner

```text
int cached;                   /* true if this session was loaded from a
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 385. 整数运算可能溢出

- Finding ID: `39ab9e399a46`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:96`
- Scanner: rule-based-scanner

```text
int written;                  /* true if this session has already been
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:96 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 386. 整数运算可能溢出

- Finding ID: `d5b5c45bc10d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:104`
- Scanner: rule-based-scanner

```text
int enabled;                  /* whether the session has been enabled for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:104 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 387. 整数运算可能溢出

- Finding ID: `5dab25ff94e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:107`
- Scanner: rule-based-scanner

```text
long maxage;                  /* seconds until session expiry */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 388. 整数运算可能溢出

- Finding ID: `4b21dd77ed97`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/session/mod_session.h:111`
- Scanner: rule-based-scanner

```text
int env;                      /* whether the session has been enabled for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/session/mod_session.h:111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 389. 整数运算可能溢出

- Finding ID: `2dd866886550`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/slotmem/mod_slotmem_plain.c:29`
- Scanner: rule-based-scanner

```text
unsigned int         num;         /* number of mem slots */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/slotmem/mod_slotmem_plain.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 390. 整数运算可能溢出

- Finding ID: `590a949418c7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/slotmem/mod_slotmem_shm.c:37`
- Scanner: rule-based-scanner

```text
unsigned int num;            /* number of mem slots */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/slotmem/mod_slotmem_shm.c:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 391. 整数运算可能溢出

- Finding ID: `e2c3905d9388`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/slotmem/mod_slotmem_shm.c:47`
- Scanner: rule-based-scanner

```text
int                  fbased;      /* filebased? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/slotmem/mod_slotmem_shm.c:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 392. 整数运算可能溢出

- Finding ID: `05b12245ad6a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_engine_io.c:1990`
- Scanner: rule-based-scanner

```text
int eos = 0; /* non-zero once EOS is seen */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_engine_io.c:1990 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 393. 整数运算可能溢出

- Finding ID: `fb2ebcdbaa76`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_engine_pphrase.c:146`
- Scanner: rule-based-scanner

```text
int nPassPhrase = (*pphrases)->nelts;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_engine_pphrase.c:146 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 394. 整数运算可能溢出

- Finding ID: `de9bf171e67c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_private.h:561`
- Scanner: rule-based-scanner

```text
int service_unavailable;  /* thouugh we negotiate SSL, no requests will be served */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_private.h:561 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 395. 整数运算可能溢出

- Finding ID: `9183f4d162f2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_private.h:562`
- Scanner: rule-based-scanner

```text
int vhost_found;          /* whether we found vhost from SNI already */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_private.h:562 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 396. 整数运算可能溢出

- Finding ID: `cab37b856e8d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_private.h:755`
- Scanner: rule-based-scanner

```text
int ocsp_verify_flags; /* Flags to use when verifying OCSP response */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_private.h:755 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 397. 整数运算可能溢出

- Finding ID: `d9987e4a00e2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_util_stapling.c:138`
- Scanner: rule-based-scanner

```text
int rv = 1; /* until further notice */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_util_stapling.c:138 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 398. 整数运算可能溢出

- Finding ID: `00227dbf50a9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `modules/ssl/ssl_util_stapling.c:569`
- Scanner: rule-based-scanner

```text
int response_status = OCSP_response_status(*prsp);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | modules/ssl/ssl_util_stapling.c:569 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 399. 整数运算可能溢出

- Finding ID: `59a5d674f1b9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `os/netware/os.h:44`
- Scanner: rule-based-scanner

```text
AP_DECLARE_DATA extern int hold_screen_on_exit; /* Indicates whether the screen should be held open on exit*/
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | os/netware/os.h:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 400. 整数运算可能溢出

- Finding ID: `8a2dd9e288ea`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/log.c:1085`
- Scanner: rule-based-scanner

```text
int item_len = (*item->func)(info, item->arg, buf + len,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/log.c:1085 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 401. 整数运算可能溢出

- Finding ID: `7b6e7e73b34c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:162`
- Scanner: rule-based-scanner

```text
static unsigned int worker_factor = DEFAULT_WORKER_FACTOR * WORKER_FACTOR_SCALE;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:162 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 402. 整数运算可能溢出

- Finding ID: `17b92ba16d6a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:165`
- Scanner: rule-based-scanner

```text
static int threads_per_child = 0;           /* ThreadsPerChild */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:165 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 403. 整数运算可能溢出

- Finding ID: `643f363bd2c8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:166`
- Scanner: rule-based-scanner

```text
static int ap_daemons_to_start = 0;         /* StartServers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:166 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 404. 整数运算可能溢出

- Finding ID: `7916a0fce334`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:167`
- Scanner: rule-based-scanner

```text
static int min_spare_threads = 0;           /* MinSpareThreads */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:167 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 405. 整数运算可能溢出

- Finding ID: `fadc6a6ce0e6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:168`
- Scanner: rule-based-scanner

```text
static int max_spare_threads = 0;           /* MaxSpareThreads */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:168 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 406. 整数运算可能溢出

- Finding ID: `e79f8a2c144d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:169`
- Scanner: rule-based-scanner

```text
static int active_daemons_limit = 0;        /* MaxRequestWorkers / ThreadsPerChild */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:169 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 407. 整数运算可能溢出

- Finding ID: `9070d2e915c9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:170`
- Scanner: rule-based-scanner

```text
static int active_daemons = 0;              /* workers that still active, i.e. are
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:170 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 408. 整数运算可能溢出

- Finding ID: `a5e433b5f04d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:172`
- Scanner: rule-based-scanner

```text
static int max_workers = 0;                 /* MaxRequestWorkers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:172 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 409. 整数运算可能溢出

- Finding ID: `d7bd81d11f1b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:173`
- Scanner: rule-based-scanner

```text
static int server_limit = 0;                /* ServerLimit */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:173 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 410. 整数运算可能溢出

- Finding ID: `394aae0dc5e5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:174`
- Scanner: rule-based-scanner

```text
static int thread_limit = 0;                /* ThreadLimit */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:174 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 411. 整数运算可能溢出

- Finding ID: `92467ef47739`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:180`
- Scanner: rule-based-scanner

```text
static int listener_is_wakeable = 0;        /* Pollset supports APR_POLLSET_WAKEABLE */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:180 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 412. 整数运算可能溢出

- Finding ID: `722b4c3aac94`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:339`
- Scanner: rule-based-scanner

```text
int pslot;  /* process slot */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:339 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 413. 整数运算可能溢出

- Finding ID: `4957b78d9d23`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:340`
- Scanner: rule-based-scanner

```text
int tslot;  /* worker slot of the thread */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:340 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 414. 整数运算可能溢出

- Finding ID: `7b236b9b2856`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:449`
- Scanner: rule-based-scanner

```text
static int ap_child_slot;       /* Current child process slot in scoreboard */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:449 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 415. 整数运算可能溢出

- Finding ID: `c3f080d7e056`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/event/event.c:3747`
- Scanner: rule-based-scanner

```text
int tmp_max_workers = active_daemons_limit * threads_per_child;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/event/event.c:3747 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 416. 整数运算可能溢出

- Finding ID: `677036610c4e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/mpmt_os2/mpmt_os2_child.c:296`
- Scanner: rule-based-scanner

```text
int stacksize = ap_thread_stacksize == 0 ? 128*1024 : ap_thread_stacksize;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/mpmt_os2/mpmt_os2_child.c:296 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 417. 整数运算可能溢出

- Finding ID: `0505b9fbe4a0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/netware/mpm_netware.c:115`
- Scanner: rule-based-scanner

```text
static int ap_threads_per_child=0;         /* Worker threads per child */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/netware/mpm_netware.c:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 418. 整数运算可能溢出

- Finding ID: `a40cc4d9bb00`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/netware/mpm_netware.c:129`
- Scanner: rule-based-scanner

```text
int hold_screen_on_exit = 0; /* Indicates whether the screen should be held open */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/netware/mpm_netware.c:129 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 419. 整数运算可能溢出

- Finding ID: `ba379273d0be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/prefork/prefork.c:94`
- Scanner: rule-based-scanner

```text
static int ap_daemons_limit=0;      /* MaxRequestWorkers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/prefork/prefork.c:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 420. 整数运算可能溢出

- Finding ID: `dbb216f0cf0d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/winnt/mpm_winnt.c:880`
- Scanner: rule-based-scanner

```text
int timeout = 30000;  /* Timeout is milliseconds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/mpm_winnt.c:880 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 421. 整数运算可能溢出

- Finding ID: `ca486e11e23d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/winnt/mpm_winnt.c:1698`
- Scanner: rule-based-scanner

```text
static int restart = 0;            /* Default is "not a restart" */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/winnt/mpm_winnt.c:1698 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 422. 整数运算可能溢出

- Finding ID: `b128482db33c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/worker/worker.c:119`
- Scanner: rule-based-scanner

```text
static int threads_per_child = 0;     /* Worker threads per child */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/worker/worker.c:119 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 423. 整数运算可能溢出

- Finding ID: `7aebff5da740`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm/worker/worker.c:2205`
- Scanner: rule-based-scanner

```text
int tmp_max_workers = ap_daemons_limit * threads_per_child;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm/worker/worker.c:2205 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 424. 整数运算可能溢出

- Finding ID: `5732026d3b73`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_common.c:140`
- Scanner: rule-based-scanner

```text
int gen;          /* which gen? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_common.c:140 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 425. 整数运算可能溢出

- Finding ID: `5b712217c034`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_common.c:141`
- Scanner: rule-based-scanner

```text
int active;       /* number of active processes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_common.c:141 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 426. 整数运算可能溢出

- Finding ID: `799244a8e1ec`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_common.c:142`
- Scanner: rule-based-scanner

```text
int done;         /* gen finished? (whether or not active processes) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_common.c:142 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 427. 整数运算可能溢出

- Finding ID: `22e7b4d33ab3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_common.c:147`
- Scanner: rule-based-scanner

```text
static int gen_head_init; /* yuck */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_common.c:147 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 428. 整数运算可能溢出

- Finding ID: `f24dca0c3155`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_common.c:443`
- Scanner: rule-based-scanner

```text
int gen = ap_config_generation - 1; /* differs from MPM generation */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_common.c:443 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 429. 整数运算可能溢出

- Finding ID: `a6d54bf10ed9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_unix.c:211`
- Scanner: rule-based-scanner

```text
int cur_action;      /* index of action we decided to take this
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_unix.c:211 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 430. 整数运算可能溢出

- Finding ID: `2c6b546281a2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/mpm_unix.c:214`
- Scanner: rule-based-scanner

```text
int next_action = terminate ? 1 : 2; /* index of first real action */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/mpm_unix.c:214 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 431. 整数运算可能溢出

- Finding ID: `8337efdb1b4d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/protocol.c:224`
- Scanner: rule-based-scanner

```text
int do_alloc = (*s == NULL), saw_eos = 0;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/protocol.c:224 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 432. 整数运算可能溢出

- Finding ID: `2ff645637dea`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/protocol.c:1821`
- Scanner: rule-based-scanner

```text
int data_sent;  /* true if the C-L filter has already sent at
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/protocol.c:1821 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 433. 整数运算可能溢出

- Finding ID: `8e8d7b58be98`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/request.c:447`
- Scanner: rule-based-scanner

```text
int count; /* Number of prev invocations of same call in this (sub)req */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/request.c:447 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 434. 整数运算可能溢出

- Finding ID: `915f8110d8ce`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util.c:3389`
- Scanner: rule-based-scanner

```text
const int c1 = (int)(*str1);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:3389 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 435. 整数运算可能溢出

- Finding ID: `e9960bcc64fc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util.c:3390`
- Scanner: rule-based-scanner

```text
const int c2 = (int)(*str2);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:3390 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 436. 整数运算可能溢出

- Finding ID: `975cebd9dd89`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util.c:3406`
- Scanner: rule-based-scanner

```text
const int c1 = (int)(*str1);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:3406 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 437. 整数运算可能溢出

- Finding ID: `c04927d60498`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util.c:3407`
- Scanner: rule-based-scanner

```text
const int c2 = (int)(*str2);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util.c:3407 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 438. 整数运算可能溢出

- Finding ID: `3a2e3bd3e139`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util_expr_parse.c:862`
- Scanner: rule-based-scanner

```text
int yybot = *yybottom;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_expr_parse.c:862 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 439. 整数运算可能溢出

- Finding ID: `6a8bf978d50e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util_expr_parse.c:1095`
- Scanner: rule-based-scanner

```text
int yyn = yypact[*yyssp];
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_expr_parse.c:1095 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 440. 整数运算可能溢出

- Finding ID: `a3c92d1ed60b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util_expr_scan.c:1725`
- Scanner: rule-based-scanner

```text
int new_size = b->yy_buf_size * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_expr_scan.c:1725 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 441. 整数运算可能溢出

- Finding ID: `45291fcafa59`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util_expr_scan.c:2187`
- Scanner: rule-based-scanner

```text
int grow_size = 8 /* arbitrary grow size */;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_expr_scan.c:2187 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 442. 整数运算可能溢出

- Finding ID: `5c80524249aa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `server/util_script.c:491`
- Scanner: rule-based-scanner

```text
int rv = (*getsfunc) (w, MAX_STRING_LEN - 1, getsfunc_data);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | server/util_script.c:491 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 443. 整数运算可能溢出

- Finding ID: `1ba34bf96eeb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:255`
- Scanner: rule-based-scanner

```text
int cbx;                    /* offset in cbuffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:255 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 444. 整数运算可能溢出

- Finding ID: `e4f34bf117fd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:256`
- Scanner: rule-based-scanner

```text
int keepalive;              /* non-zero if a keep-alive request */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:256 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 445. 整数运算可能溢出

- Finding ID: `18d11c5f4bfe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:257`
- Scanner: rule-based-scanner

```text
int gotheader;              /* non-zero if we have the entire header in
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:257 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 446. 整数运算可能溢出

- Finding ID: `67ba6ccf3dc4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:286`
- Scanner: rule-based-scanner

```text
int verbosity = 0;      /* no verbosity by default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:286 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 447. 整数运算可能溢出

- Finding ID: `689c28288b0f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:287`
- Scanner: rule-based-scanner

```text
int recverrok = 0;      /* ok to proceed after socket receive errors */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:287 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 448. 整数运算可能溢出

- Finding ID: `4392145abaf9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:290`
- Scanner: rule-based-scanner

```text
int send_body = 0;      /* non-zero if sending body with request */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:290 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 449. 整数运算可能溢出

- Finding ID: `3556202eac90`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:291`
- Scanner: rule-based-scanner

```text
int requests = 1;       /* Number of requests to make */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:291 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 450. 整数运算可能溢出

- Finding ID: `bbb3a9d0dd02`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:292`
- Scanner: rule-based-scanner

```text
int heartbeatres = 100; /* How often do we say we're alive */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:292 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 451. 整数运算可能溢出

- Finding ID: `e7387e5240f1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:293`
- Scanner: rule-based-scanner

```text
int concurrency = 1;    /* Number of multiple requests to make */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:293 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 452. 整数运算可能溢出

- Finding ID: `fdf728b160bf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:294`
- Scanner: rule-based-scanner

```text
int percentile = 1;     /* Show percentile served */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:294 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 453. 整数运算可能溢出

- Finding ID: `305304771848`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:295`
- Scanner: rule-based-scanner

```text
int nolength = 0;       /* Accept variable document length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:295 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 454. 整数运算可能溢出

- Finding ID: `5f24a3091090`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:296`
- Scanner: rule-based-scanner

```text
int confidence = 1;     /* Show confidence estimator and warnings */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:296 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 455. 整数运算可能溢出

- Finding ID: `4b61dcd32c3d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:297`
- Scanner: rule-based-scanner

```text
int tlimit = 0;         /* time limit in secs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:297 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 456. 整数运算可能溢出

- Finding ID: `bd251e8b84ae`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:298`
- Scanner: rule-based-scanner

```text
int keepalive = 0;      /* try and do keepalive connections */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:298 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 457. 整数运算可能溢出

- Finding ID: `a5c1a33ec99a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:299`
- Scanner: rule-based-scanner

```text
int windowsize = 0;     /* we use the OS default window size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:299 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 458. 整数运算可能溢出

- Finding ID: `9a3de31909bd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:312`
- Scanner: rule-based-scanner

```text
int proxyport = 0;      /* proxy port */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:312 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 459. 整数运算可能溢出

- Finding ID: `50073c762e74`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:325`
- Scanner: rule-based-scanner

```text
int opt_useragent = 0;  /* was an optional "User-Agent:" header specified? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:325 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 460. 整数运算可能溢出

- Finding ID: `5af37c76114b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:326`
- Scanner: rule-based-scanner

```text
int opt_accept = 0;     /* was an optional "Accept:" header specified? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:326 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 461. 整数运算可能溢出

- Finding ID: `148bf6ecfeb3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:331`
- Scanner: rule-based-scanner

```text
int use_html = 0;       /* use html in the report */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:331 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 462. 整数运算可能溢出

- Finding ID: `17972f2753b9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:340`
- Scanner: rule-based-scanner

```text
int started = 0;           /* number of requests started, so no excess */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:340 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 463. 整数运算可能溢出

- Finding ID: `bbce5cc4df66`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:341`
- Scanner: rule-based-scanner

```text
int done = 0;              /* number of requests we have done */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:341 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 464. 整数运算可能溢出

- Finding ID: `c41e928bdb1f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:342`
- Scanner: rule-based-scanner

```text
int doneka = 0;            /* number of keep alive connections done */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:342 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 465. 整数运算可能溢出

- Finding ID: `de5865cf3df4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:343`
- Scanner: rule-based-scanner

```text
int good = 0, bad = 0;     /* number of good and bad requests */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:343 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 466. 整数运算可能溢出

- Finding ID: `682b1cd8d7d3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:344`
- Scanner: rule-based-scanner

```text
int epipe = 0;             /* number of broken pipe writes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:344 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 467. 整数运算可能溢出

- Finding ID: `2ae115d6d3aa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:345`
- Scanner: rule-based-scanner

```text
int err_length = 0;        /* requests failed due to response length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:345 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 468. 整数运算可能溢出

- Finding ID: `a548f3b7cb5c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:346`
- Scanner: rule-based-scanner

```text
int err_conn = 0;          /* requests failed due to connection drop */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:346 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 469. 整数运算可能溢出

- Finding ID: `1249ad53dd26`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:347`
- Scanner: rule-based-scanner

```text
int err_recv = 0;          /* requests failed due to broken read */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:347 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 470. 整数运算可能溢出

- Finding ID: `266b4d9c7881`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:348`
- Scanner: rule-based-scanner

```text
int err_except = 0;        /* requests failed due to exception */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:348 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 471. 整数运算可能溢出

- Finding ID: `d09e7d74b95d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:349`
- Scanner: rule-based-scanner

```text
int err_response = 0;      /* requests with invalid or non-200 response */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:349 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 472. 整数运算可能溢出

- Finding ID: `0ffa3223e2ce`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/ab.c:362`
- Scanner: rule-based-scanner

```text
int tls_use_sni = 1;         /* used by default, -I disables it */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/ab.c:362 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 473. 整数运算可能溢出

- Finding ID: `80216517d511`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:76`
- Scanner: rule-based-scanner

```text
int type;         /* type of file/fileset: TEMP, HEADER, DATA, HEADERDATA */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 474. 整数运算可能溢出

- Finding ID: `abd3a8938fb0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:96`
- Scanner: rule-based-scanner

```text
static int delcount;    /* file deletion count for nice mode */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:96 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 475. 整数运算可能溢出

- Finding ID: `8baa1ca473e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:97`
- Scanner: rule-based-scanner

```text
static int interrupted; /* flag: true if SIGINT or SIGTERM occurred */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 476. 整数运算可能溢出

- Finding ID: `c02389408eb3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:98`
- Scanner: rule-based-scanner

```text
static int realclean;   /* flag: true means user said apache is not running */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:98 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 477. 整数运算可能溢出

- Finding ID: `80e1154eb9e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:99`
- Scanner: rule-based-scanner

```text
static int verbose;     /* flag: true means print statistics */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:99 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 478. 整数运算可能溢出

- Finding ID: `618d4fc4ea58`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:100`
- Scanner: rule-based-scanner

```text
static int benice;      /* flag: true means nice mode is activated */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:100 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 479. 整数运算可能溢出

- Finding ID: `1fcf6595c5d6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:101`
- Scanner: rule-based-scanner

```text
static int dryrun;      /* flag: true means dry run, don't actually delete
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:101 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 480. 整数运算可能溢出

- Finding ID: `4b001121b9fd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:103`
- Scanner: rule-based-scanner

```text
static int deldirs;     /* flag: true means directories should be deleted */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 481. 整数运算可能溢出

- Finding ID: `e3541428d037`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:104`
- Scanner: rule-based-scanner

```text
static int listurls;    /* flag: true means list cached urls */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:104 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 482. 整数运算可能溢出

- Finding ID: `c2024f52c542`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:105`
- Scanner: rule-based-scanner

```text
static int listextended;/* flag: true means list cached urls */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:105 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 483. 整数运算可能溢出

- Finding ID: `a606e464c5e6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `support/htcacheclean.c:106`
- Scanner: rule-based-scanner

```text
static int baselen;     /* string length of the path to the proxy directory */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | support/htcacheclean.c:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |
