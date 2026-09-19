# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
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
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 224
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 224
- Evidence ledger entries: 669

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 213 | 2.69s | Rule scanner completed with 213 finding(s). | experiments\results\historical-20\20260716-final\targets\openvpn\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 38 | 23.72s | Semgrep completed with 38 finding(s). | experiments\results\historical-20\20260716-final\targets\openvpn\tool-execution\semgrep-execution.json |
| gitleaks | completed | 15 | 0.84s | Gitleaks completed with 15 finding(s). | experiments\results\historical-20\20260716-final\targets\openvpn\tool-execution\gitleaks-execution.json |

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
| 生成本地复核清单 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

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
