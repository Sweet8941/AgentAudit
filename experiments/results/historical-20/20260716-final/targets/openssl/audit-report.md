# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\openssl-master`
- Source files: 1803
- Languages: C(1356), C/C++(428), Python(1), Ruby(1), Shell(17)
- Frameworks: None detected
- Dependency files: None found
- Entry points: 1
- Symbols indexed: 3
- Data-flow facts: 758

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 558
- Critical / High: 135
- Priority triage: 16
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 558
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 558
- Evidence ledger entries: 1271

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 646 | 14.85s | Rule scanner completed with 646 finding(s). | experiments\results\historical-20\20260716-final\targets\openssl\tool-execution\rule-based-scanner-execution.json |
| semgrep | failed | 0 | 180.34s | Semgrep produced no JSON output. Exit code: 124. Details: Command timed out after 180s: C:\Users\yayag\anaconda3\python.exe -c import sys; sys.argv[0]='semgrep'; from semgrep.console_scripts.pysemgrep import main; main() scan --config auto --json --quiet E:\Code\semester6\AgentAudit\test\openssl-master | experiments\results\historical-20\20260716-final\targets\openssl\tool-execution\semgrep-execution.json |
| gitleaks | completed | 6949 | 9.60s | Gitleaks completed with 6949 finding(s). | experiments\results\historical-20\20260716-final\targets\openssl\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Secret Exposure | `fuzz/server.c` | 204 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `fuzz/server.c` | 296 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/ca-key.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/client.pem` | 26 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/dsa-ca.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/dsa-pca.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/pca-key.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/privkey.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/rsa8192.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/s1024key.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/s512-key.pem` | 1 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/server.pem` | 20 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `apps/server2.pem` | 26 | 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `crypto/des/asm/dest4-sparcv9.pl` | 99 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `crypto/objects/obj_dat.h` | 1273 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| Critical | priority | Secret Exposure | `providers/implementations/kdfs/x942kdf.c` | 278 | 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations. | Needs Review | 0.60 |
| High | review | Buffer Overflow | `apps/engine.c` | 88 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/opt.c` | 1095 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/opt.c` | 1100 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/s_cb.c` | 416 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/vms_term_sock.c` | 343 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/vms_term_sock.c` | 345 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/vms_term_sock.c` | 359 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/vms_term_sock.c` | 519 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/lib/vms_term_sock.c` | 576 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/passwd.c` | 592 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/s_client.c` | 2050 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/speed.c` | 1994 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `apps/speed.c` | 2299 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/LPdir_vms.c` | 126 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/LPdir_vms.c` | 127 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/LPdir_vms.c` | 134 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/LPdir_win.c` | 157 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/LPdir_win.c` | 159 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/LPdir_win.c` | 161 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_addr.c` | 875 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_addr.c` | 879 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_cb.c` | 65 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_cb.c` | 79 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_dump.c` | 53 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_dump.c` | 63 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_err.c` | 29 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_err.c` | 31 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock.c` | 115 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock.c` | 280 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock.c` | 281 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock.c` | 282 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock.c` | 367 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock.c` | 371 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock2.c` | 233 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bio_sock2.c` | 237 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 208 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 210 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 217 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 219 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 452 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 483 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 491 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 506 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 610 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 612 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 621 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 623 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 661 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 663 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 672 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 674 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 855 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 897 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1083 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1133 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1143 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1184 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1387 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1431 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1467 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1626 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_dgram.c` | 1697 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/bio/bss_log.c` | 284 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dl.c` | 205 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dl.c` | 207 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dl.c` | 240 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dl.c` | 242 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dl.c` | 244 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dlfcn.c` | 246 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dlfcn.c` | 248 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dlfcn.c` | 274 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dlfcn.c` | 276 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_dlfcn.c` | 278 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 188 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 192 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 296 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 398 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 399 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 479 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_vms.c` | 481 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_win32.c` | 342 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_win32.c` | 472 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/dso/dso_win32.c` | 474 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/engine/eng_ctrl.c` | 113 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/engine/eng_ctrl.c` | 118 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/ess/ess_lib.c` | 235 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/ess/ess_lib.c` | 237 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/evp/ctrl_params_translate.c` | 564 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/o_str.c` | 29 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/pem/pem_lib.c` | 104 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/rand/rand_egd.c` | 124 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/rand/randfile.c` | 309 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/rand/randfile.c` | 313 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/rand/randfile.c` | 315 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/rand/randfile.c` | 317 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/s390xcap.c` | 682 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/siphash/siphash.c` | 175 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/trace.c` | 51 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/ts/ts_rsp_verify.c` | 380 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/ts/ts_rsp_verify.c` | 383 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `crypto/ts/ts_rsp_verify.c` | 388 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `e_os.h` | 284 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `e_os.h` | 342 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `fuzz/test-corpus.c` | 82 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `fuzz/test-corpus.c` | 89 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/internal/sockets.h` | 40 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/internal/sockets.h` | 46 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/internal/sockets.h` | 48 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `include/internal/sockets.h` | 49 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `providers/implementations/encode_decode/decode_spki2typespki.c` | 87 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `providers/implementations/rands/drbg_ctr.c` | 700 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `providers/implementations/rands/seeding/rand_vms.c` | 408 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `providers/implementations/signature/sm2_sig.c` | 129 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `ssl/ssl_lib.c` | 2819 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `ssl/ssl_lib.c` | 5525 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `ssl/ssl_lib.c` | 5530 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `ssl/ssl_lib.c` | 5536 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `ssl/statem/statem_lib.c` | 236 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| High | review | Buffer Overflow | `ssl/statem/statem_lib.c` | 238 | C/C++ 不安全内存操作函数 | Needs Verification | 0.40 |
| Medium | context | Integer Overflow | `apps/cmp.c` | 706 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/cmp.c` | 1278 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/cmp.c` | 2035 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/cmp.c` | 2712 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/fipsinstall.c` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/include/s_apps.h` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/include/s_apps.h` | 89 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/include/s_apps.h` | 90 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/include/s_apps.h` | 91 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/app_x509.c` | 92 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/apps.c` | 802 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/apps.c` | 821 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/apps.c` | 2249 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/cmp_mock_srv.c` | 25 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/cmp_mock_srv.c` | 27 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/cmp_mock_srv.c` | 28 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/cmp_mock_srv.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/cmp_mock_srv.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/engine_loader.c` | 41 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/http_server.c` | 43 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/s_cb.c` | 1147 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/lib/s_cb.c` | 1462 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/list.c` | 373 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/passwd.c` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/passwd.c` | 521 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/req.c` | 1624 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/s_server.c` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/s_server.c` | 1037 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/speed.c` | 102 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/speed.c` | 1264 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `apps/x509.c` | 279 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/LPdir_unix.c` | 114 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/LPdir_unix.c` | 155 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/LPdir_vms.c` | 194 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/asn1/asn_mime.c` | 994 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/asn1/i2d_evp.c` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bf/bf_cfb64.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bf/bf_ofb64.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bf_lbuf.c` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bf_lbuf.c` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bf_prefix.c` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bf_prefix.c` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_addr.c` | 655 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_lib.c` | 941 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 105 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 108 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 109 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 112 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bio_local.h` | 126 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_acpt.c` | 21 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_acpt.c` | 22 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_bio.c` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_bio.c` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_bio.c` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_bio.c` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_dgram.c` | 276 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_dgram.c` | 587 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bio/bss_dgram.c` | 638 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_exp.c` | 817 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_gf2m.c` | 625 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_kron.c` | 20 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_local.h` | 228 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_local.h` | 230 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_local.h` | 231 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_local.h` | 237 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/bn_local.h` | 263 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/bn/rsaz_exp_x2.c` | 137 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cast/c_cfb64.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cast/c_ofb64.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_client.c` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_client.c` | 318 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_client.c` | 534 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 84 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 87 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 97 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 98 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 105 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 113 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 118 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 122 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_local.h` | 124 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_msg.c` | 133 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_server.c` | 35 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_server.c` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_server.c` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cmp/cmp_server.c` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/cms/cms_att.c` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/comp/c_zlib.c` | 273 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/comp/c_zlib.c` | 276 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/comp/c_zlib.c` | 278 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/comp/c_zlib.c` | 279 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/comp/c_zlib.c` | 280 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/comp/comp_local.h` | 11 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/conf/conf_def.c` | 947 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/conf/conf_def.c` | 965 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/conf/conf_lib.c` | 355 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/core_algorithm.c` | 18 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/core_algorithm.c` | 116 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/core_namemap.c` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/core_namemap.c` | 218 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/crmf/crmf_lib.c` | 616 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/crmf/crmf_lib.c` | 618 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ctype.c` | 254 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/des/cfb64ede.c` | 31 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/des/cfb64enc.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/des/ofb64ede.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/des/ofb64enc.c` | 28 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/dh/dh_local.h` | 40 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/dsa/dsa_local.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/dsa/dsa_pmeth.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/dsa/dsa_pmeth.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/curve448/curve448.c` | 252 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/curve448/curve448.c` | 558 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_curve.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_local.h` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_local.h` | 214 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_local.h` | 215 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_local.h` | 216 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_local.h` | 306 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_local.h` | 321 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_mult.c` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_mult.c` | 40 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_mult.c` | 42 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_mult.c` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_mult.c` | 417 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ec_mult.c` | 433 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ec/ecp_nistz256.c` | 69 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/encode_decode/decoder_lib.c` | 480 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/encode_decode/decoder_lib.c` | 481 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/encode_decode/decoder_lib.c` | 833 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/encode_decode/decoder_meth.c` | 90 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/encode_decode/encoder_lib.c` | 31 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/encode_decode/encoder_meth.c` | 90 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/engine/eng_openssl.c` | 226 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/bio_b64.c` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/bio_b64.c` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/bio_b64.c` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/bio_enc.c` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/bio_ok.c` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/bio_ok.c` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/ctrl_params_translate.c` | 237 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/ctrl_params_translate.c` | 238 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/ctrl_params_translate.c` | 239 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/ctrl_params_translate.c` | 259 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 55 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 85 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 87 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 90 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 105 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 114 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 271 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 553 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 607 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 676 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes.c` | 3138 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes_cbc_hmac_sha1.c` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes_cbc_hmac_sha1.c` | 413 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes_cbc_hmac_sha256.c` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aes_cbc_hmac_sha256.c` | 428 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 35 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 40 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 41 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 51 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_aria.c` | 55 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_rc2.c` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/evp/e_rc4.c` | 91 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_rc4_hmac_md5.c` | 81 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/evp/e_rc4_hmac_md5.c` | 102 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/evp/e_rc4_hmac_md5.c` | 130 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/evp/e_rc4_hmac_md5.c` | 132 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/evp/e_rc4_hmac_md5.c` | 145 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/evp/e_rc4_hmac_md5.c` | 164 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/e_rc5.c` | 32 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_fetch.c` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_fetch.c` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_lib.c` | 83 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_lib.c` | 174 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 40 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 41 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 49 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 50 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_local.h` | 95 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/evp_pbe.c` | 183 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/p_lib.c` | 1128 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/evp/p_lib.c` | 1165 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ffc/ffc_params_generate.c` | 319 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 44 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 46 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 47 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 52 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 58 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 60 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 63 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/http/http_client.c` | 347 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/idea/i_cfb64.c` | 31 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/idea/i_ofb64.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/lhash/lhash_local.h` | 27 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/lhash/lhash_local.h` | 28 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/md5/md5_one.c` | 25 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/mem_sec.c` | 312 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/modes/ccm128.c` | 43 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/modes/ccm128.c` | 434 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/modes/wrap128.c` | 194 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/modes/wrap128.c` | 195 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/o_str.c` | 230 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/o_time.c` | 189 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/param_build.c` | 359 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/param_build.c` | 361 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/params_dup.c` | 25 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/params_dup.c` | 26 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/params_dup.c` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/pem/pem_lib.c` | 419 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/pem/pem_lib.c` | 420 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/pem/pvkfmt.c` | 958 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/pem/pvkfmt.c` | 973 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/provider_core.c` | 166 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/punycode.c` | 125 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rc2/rc2cfb64.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rc2/rc2ofb64.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/rc4/rc4_enc.c` | 27 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rc5/rc5cfb64.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rc5/rc5ofb64.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/rsa/rsa_ameth.c` | 236 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/rsa/rsa_ameth.c` | 260 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rsa/rsa_lib.c` | 223 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rsa/rsa_lib.c` | 226 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rsa/rsa_lib.c` | 227 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rsa/rsa_lib.c` | 228 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/rsa/rsa_lib.c` | 229 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `crypto/sha/sha1_one.c` | 38 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/stack/stack.c` | 159 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/store/store_meth.c` | 93 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ts/ts_local.h` | 113 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ts/ts_local.h` | 115 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ui/ui_local.h` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ui/ui_local.h` | 77 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ui/ui_local.h` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/ui/ui_local.h` | 91 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/whrlpool/wp_dgst.c` | 78 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/pcy_tree.c` | 92 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/v3_utl.c` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/v3_utl.c` | 585 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_cmp.c` | 241 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 25 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 26 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 27 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 28 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 33 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 102 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 103 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_local.h` | 116 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `crypto/x509/x509_vfy.c` | 1205 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_devcrypto.c` | 107 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_devcrypto.c` | 108 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_loader_attic.c` | 1572 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_ossltest.c` | 277 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_padlock.c` | 88 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_padlock.c` | 89 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `engines/e_padlock.c` | 608 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/asn1.h` | 119 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/evp.h` | 94 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/evp.h` | 262 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 73 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 78 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 79 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 80 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 81 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rand_pool.h` | 82 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/rsa.h` | 23 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/x509.h` | 34 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/x509.h` | 35 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/crypto/x509.h` | 41 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/cryptlib.h` | 121 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/cryptlib.h` | 123 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/dane.h` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/dane.h` | 74 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/dane.h` | 75 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/dane.h` | 76 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/ffc.h` | 99 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/ffc.h` | 106 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/sha3.h` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/sha3.h` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/internal/sha3.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/buffer.h` | 43 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/buffer.h` | 45 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/cast.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/core.h` | 84 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/core.h` | 86 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/core.h` | 87 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/engine.h` | 258 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/engine.h` | 261 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `include/openssl/md5.h` | 52 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `include/openssl/mdc2.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `include/openssl/rc4.h` | 37 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `include/openssl/sha.h` | 55 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/common/capabilities.c` | 25 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/common/capabilities.c` | 26 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/common/capabilities.c` | 27 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/common/capabilities.c` | 28 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/common/capabilities.c` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/common/capabilities.c` | 30 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/fips/self_test_kats.c` | 258 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha.h` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c` | 138 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c` | 380 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c` | 142 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c` | 403 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_ccm.h` | 42 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_gcm.h` | 32 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_ocb.h` | 29 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_siv.h` | 25 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_siv.h` | 27 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_siv.h` | 28 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_aes_xts_hw.c` | 22 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c` | 78 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c` | 106 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c` | 108 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c` | 123 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c` | 142 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `providers/implementations/ciphers/cipher_rc4_hw.c` | 32 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/cipher_rc5.h` | 19 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/ciphercommon_block.c` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/ciphers/ciphercommon_block.c` | 111 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/encode_decode/decode_msblob2key.c` | 39 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/encode_decode/decode_pvk2key.c` | 40 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon.h` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon.h` | 56 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon.h` | 57 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon.h` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon.h` | 72 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon.h` | 73 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_ccm.h` | 38 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_gcm.h` | 36 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_gcm.h` | 37 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_gcm.h` | 48 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_gcm.h` | 53 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_gcm.h` | 61 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/include/prov/ciphercommon_gcm.h` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/kdfs/sskdf.c` | 64 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/kdfs/x942kdf.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/keymgmt/dh_kmgmt.c` | 65 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/keymgmt/dh_kmgmt.c` | 66 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/keymgmt/dh_kmgmt.c` | 67 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/keymgmt/dsa_kmgmt.c` | 62 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/keymgmt/dsa_kmgmt.c` | 63 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `providers/implementations/rands/drbg_hash.c` | 80 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/record/tls_pad.c` | 78 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/record/tls_pad.c` | 124 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/record/tls_pad.c` | 220 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/s3_cbc.c` | 178 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `ssl/ssl_ciph.c` | 1790 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `ssl/ssl_ciph.c` | 1796 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_lib.c` | 117 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 475 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 476 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 477 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 478 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 555 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 594 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 600 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 602 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 604 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 616 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 822 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 824 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 825 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 826 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 827 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 886 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 887 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 888 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 889 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 890 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 891 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 892 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 893 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 894 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 895 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 896 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 1263 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 1264 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 1443 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 1834 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 1912 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 1913 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/ssl_local.h` | 2129 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/statem/statem_lib.c` | 2352 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/t1_lib.c` | 2533 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/t1_lib.c` | 2534 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/t1_trce.c` | 747 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `ssl/t1_trce.c` | 1222 | 整数运算可能溢出 | Candidate | 0.40 |
| Medium | context | Integer Overflow | `util/check-format-test-negatives.c` | 65 | 整数运算可能溢出 | Candidate | 0.40 |

## Finding Details

### 1. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `4fe163687365`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `fuzz/server.c:204`
- Scanner: multi-scanner

```text
REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `private-key` detected a secret-like value. | rule-based-scanner: 规则 `private-key-material` 命中了高风险代码模式。

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | fuzz/server.c:204 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 2. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `425f3bec3a11`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `fuzz/server.c:296`
- Scanner: multi-scanner

```text
REDACTED
```

Scanner evidence: gitleaks: Gitleaks rule `private-key` detected a secret-like value. | rule-based-scanner: 规则 `private-key-material` 命中了高风险代码模式。

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | fuzz/server.c:296 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | multi-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 3. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `376f45009035`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/ca-key.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/ca-key.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 4. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `659d0b5c9018`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/client.pem:26`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/client.pem:26 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 5. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `433fe856d841`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/dsa-ca.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/dsa-ca.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 6. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `dca64bf93fda`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/dsa-pca.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/dsa-pca.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 7. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `3a8903ffad0c`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/pca-key.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/pca-key.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 8. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `3977ccd44cb6`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/privkey.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/privkey.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 9. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `719755dfe1e4`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/rsa8192.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/rsa8192.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 10. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `274a8f9bf9c0`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/s1024key.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/s1024key.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 11. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `d8bb91809c44`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/s512-key.pem:1`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/s512-key.pem:1 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 12. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `bb1be3e617c8`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/server.pem:20`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/server.pem:20 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 13. 疑似泄露密钥：Identified a Private Key, which may compromise cryptographic security and sensitive data encryption.

- Finding ID: `b2b8e3f7e04f`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `apps/server2.pem:26`
- Scanner: gitleaks

```text
REDACTED
```

Scanner evidence: Gitleaks rule `private-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | apps/server2.pem:26 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 14. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `41abfa0a7fbc`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `crypto/des/asm/dest4-sparcv9.pl:99`
- Scanner: gitleaks

```text
des_t4_key_expand,REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | crypto/des/asm/dest4-sparcv9.pl:99 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 15. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `f6c41d9ede4d`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `crypto/objects/obj_dat.h:1273`
- Scanner: gitleaks

```text
REDACTED", "REDACTED"
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | crypto/objects/obj_dat.h:1273 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 16. 疑似泄露密钥：Detected a Generic API Key, potentially exposing access to various services and sensitive operations.

- Finding ID: `f4ca92692c39`
- Category: Secret Exposure
- Severity: Critical
- Confidence: High
- Location: `providers/implementations/kdfs/x942kdf.c:278`
- Scanner: gitleaks

```text
derived_key_len > REDACTED
```

Scanner evidence: Gitleaks rule `generic-api-key` detected a secret-like value.

Recommendation: 立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | gitleaks | providers/implementations/kdfs/x942kdf.c:278 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | gitleaks | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 17. C/C++ 不安全内存操作函数

- Finding ID: `89e8c81edf41`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/engine.c:88`
- Scanner: rule-based-scanner

```text
strcpy(p, s);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/engine.c:88 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 18. C/C++ 不安全内存操作函数

- Finding ID: `942e7afff7db`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/opt.c:1095`
- Scanner: rule-based-scanner

```text
p += strlen(strcpy(p, o->name));
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/opt.c:1095 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 19. C/C++ 不安全内存操作函数

- Finding ID: `b013000c9f1d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/opt.c:1100`
- Scanner: rule-based-scanner

```text
p += strlen(strcpy(p, valtype2param(o)));
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/opt.c:1100 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 20. C/C++ 不安全内存操作函数

- Finding ID: `1687232b3b8b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/s_cb.c:416`
- Scanner: rule-based-scanner

```text
strcpy(name, "?");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/s_cb.c:416 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 21. C/C++ 不安全内存操作函数

- Finding ID: `a47202603aba`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/vms_term_sock.c:343`
- Scanner: rule-based-scanner

```text
status = getsockname (SockDesc1, (struct sockaddr *) &sin, &slen);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/vms_term_sock.c:343 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 22. C/C++ 不安全内存操作函数

- Finding ID: `88aed35e9972`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/vms_term_sock.c:345`
- Scanner: rule-based-scanner

```text
LogMessage ("CreateSocketPair: getsockname () - %d", errno);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/vms_term_sock.c:345 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 23. C/C++ 不安全内存操作函数

- Finding ID: `f26ad43d3680`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/vms_term_sock.c:359`
- Scanner: rule-based-scanner

```text
sprintf (AscTimeBuff, "0 0:0:%02d.00", SOCKET_PAIR_TIMEOUT_VALUE);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/vms_term_sock.c:359 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 24. C/C++ 不安全内存操作函数

- Finding ID: `508c89268746`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/vms_term_sock.c:519`
- Scanner: rule-based-scanner

```text
strcat (TerminalDeviceBuff, "\n");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/vms_term_sock.c:519 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 25. C/C++ 不安全内存操作函数

- Finding ID: `754c686e119d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/lib/vms_term_sock.c:576`
- Scanner: rule-based-scanner

```text
sprintf (MsgBuff, "%02d-%s-%04d %02d:%02d:%02d [%08X] %s\n",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/vms_term_sock.c:576 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 26. C/C++ 不安全内存操作函数

- Finding ID: `35f81dad463c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/passwd.c:592`
- Scanner: rule-based-scanner

```text
sprintf(tmp_buf, "rounds=%u", rounds);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/passwd.c:592 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 27. C/C++ 不安全内存操作函数

- Finding ID: `162742bec121`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/s_client.c:2050`
- Scanner: rule-based-scanner

```text
BIO_printf(bio_err, "getsockname:errno=%d\n",
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/s_client.c:2050 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 28. C/C++ 不安全内存操作函数

- Finding ID: `bb1b10992836`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/speed.c:1994`
- Scanner: rule-based-scanner

```text
sprintf(evp_hmac_name, "hmac(%s)", evp_mac_mdname);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/speed.c:1994 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 29. C/C++ 不安全内存操作函数

- Finding ID: `42a60e2f9e62`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `apps/speed.c:2299`
- Scanner: rule-based-scanner

```text
sprintf(evp_cmac_name, "cmac(%s)", evp_mac_ciphername);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/speed.c:2299 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 30. C/C++ 不安全内存操作函数

- Finding ID: `37963f81ab3d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/LPdir_vms.c:126`
- Scanner: rule-based-scanner

```text
strcpy((*ctx)->filespec, directory);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_vms.c:126 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 31. C/C++ 不安全内存操作函数

- Finding ID: `7d36f1ee282e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/LPdir_vms.c:127`
- Scanner: rule-based-scanner

```text
strcat((*ctx)->filespec, "*.*;");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_vms.c:127 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 32. C/C++ 不安全内存操作函数

- Finding ID: `82b643315359`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/LPdir_vms.c:134`
- Scanner: rule-based-scanner

```text
strcpy(ctx_filespec_32p, (*ctx)->filespec);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_vms.c:134 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 33. C/C++ 不安全内存操作函数

- Finding ID: `08693a07c4e2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/LPdir_win.c:157`
- Scanner: rule-based-scanner

```text
strcpy(buf, directory);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_win.c:157 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 34. C/C++ 不安全内存操作函数

- Finding ID: `daab8f344c8d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/LPdir_win.c:159`
- Scanner: rule-based-scanner

```text
strcpy(buf + dirlen, "/*");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_win.c:159 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 35. C/C++ 不安全内存操作函数

- Finding ID: `c3e164e2d35f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/LPdir_win.c:161`
- Scanner: rule-based-scanner

```text
strcpy(buf + dirlen, "*");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_win.c:161 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 36. C/C++ 不安全内存操作函数

- Finding ID: `5e3c957b736e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_addr.c:875`
- Scanner: rule-based-scanner

```text
se = getservbyname(service, proto);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_addr.c:875 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 37. C/C++ 不安全内存操作函数

- Finding ID: `dfab61933c90`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_addr.c:879`
- Scanner: rule-based-scanner

```text
"calling getservbyname()");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_addr.c:879 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 38. C/C++ 不安全内存操作函数

- Finding ID: `e025abd911e5`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_cb.c:65`
- Scanner: rule-based-scanner

```text
BIO_snprintf(p, left, "gets(%zu) - %s\n", len,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_cb.c:65 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 39. C/C++ 不安全内存操作函数

- Finding ID: `10dd3b65bf35`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_cb.c:79`
- Scanner: rule-based-scanner

```text
BIO_snprintf(p, left, "gets return %d processed: %zu\n", ret, l);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_cb.c:79 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 40. C/C++ 不安全内存操作函数

- Finding ID: `d390e2ec6e46`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_dump.c:53`
- Scanner: rule-based-scanner

```text
strcpy(buf + n, "   ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_dump.c:53 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 41. C/C++ 不安全内存操作函数

- Finding ID: `9915c050125a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_dump.c:63`
- Scanner: rule-based-scanner

```text
strcpy(buf + n, "  ");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_dump.c:63 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 42. C/C++ 不安全内存操作函数

- Finding ID: `18317602c5fa`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_err.c:29`
- Scanner: rule-based-scanner

```text
{ERR_PACK(ERR_LIB_BIO, 0, BIO_R_GETSOCKNAME_ERROR), "getsockname error"},
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_err.c:29 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 43. C/C++ 不安全内存操作函数

- Finding ID: `681d7259fd84`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_err.c:31`
- Scanner: rule-based-scanner

```text
"getsockname truncated address"},
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_err.c:31 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 44. C/C++ 不安全内存操作函数

- Finding ID: `7e96a870eb91`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock.c:115`
- Scanner: rule-based-scanner

```text
i = getsockopt(sock, SOL_SOCKET, SO_ERROR, (void *)&j, &size);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock.c:115 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 45. C/C++ 不安全内存操作函数

- Finding ID: `fc714a2c2966`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock.c:280`
- Scanner: rule-based-scanner

```text
strcpy(*ip_port, host);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock.c:280 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 46. C/C++ 不安全内存操作函数

- Finding ID: `e6404a61a3b2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock.c:281`
- Scanner: rule-based-scanner

```text
strcat(*ip_port, ":");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock.c:281 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 47. C/C++ 不安全内存操作函数

- Finding ID: `6d749753e837`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock.c:282`
- Scanner: rule-based-scanner

```text
strcat(*ip_port, port);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock.c:282 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 48. C/C++ 不安全内存操作函数

- Finding ID: `152dbbfc3f20`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock.c:367`
- Scanner: rule-based-scanner

```text
ret = getsockname(sock, BIO_ADDR_sockaddr_noconst(info->addr),
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock.c:367 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 49. C/C++ 不安全内存操作函数

- Finding ID: `c533359d2bd3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock.c:371`
- Scanner: rule-based-scanner

```text
"calling getsockname()");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock.c:371 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 50. C/C++ 不安全内存操作函数

- Finding ID: `135f5f6a8de4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock2.c:233`
- Scanner: rule-based-scanner

```text
if (getsockopt(sock, SOL_SOCKET, SO_TYPE,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock2.c:233 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 51. C/C++ 不安全内存操作函数

- Finding ID: `6d96e3d444bd`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bio_sock2.c:237`
- Scanner: rule-based-scanner

```text
"calling getsockopt()");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_sock2.c:237 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 52. C/C++ 不安全内存操作函数

- Finding ID: `85e643225346`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:208`
- Scanner: rule-based-scanner

```text
if (getsockopt(b->num, SOL_SOCKET, SO_RCVTIMEO,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:208 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 53. C/C++ 不安全内存操作函数

- Finding ID: `12370c5a43e9`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:210`
- Scanner: rule-based-scanner

```text
perror("getsockopt");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:210 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 54. C/C++ 不安全内存操作函数

- Finding ID: `ed40400da62d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:217`
- Scanner: rule-based-scanner

```text
if (getsockopt(b->num, SOL_SOCKET, SO_RCVTIMEO,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:217 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 55. C/C++ 不安全内存操作函数

- Finding ID: `bba6b70cc98c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:219`
- Scanner: rule-based-scanner

```text
perror("getsockopt");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:219 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 56. C/C++ 不安全内存操作函数

- Finding ID: `62304872ab15`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:452`
- Scanner: rule-based-scanner

```text
if (getsockname(b->num, &addr.sa, &addr_len) < 0) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:452 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 57. C/C++ 不安全内存操作函数

- Finding ID: `2ff86d059018`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:483`
- Scanner: rule-based-scanner

```text
if (getsockname(b->num, &addr.sa, &addr_len) < 0) {
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:483 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 58. C/C++ 不安全内存操作函数

- Finding ID: `7217298b6ffe`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:491`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_IP, IP_MTU, (void *)&sockopt_val,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:491 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 59. C/C++ 不安全内存操作函数

- Finding ID: `48d21b031dfe`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:506`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_IPV6, IPV6_MTU,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:506 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 60. C/C++ 不安全内存操作函数

- Finding ID: `db0f068ff56f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:610`
- Scanner: rule-based-scanner

```text
if (getsockopt(b->num, SOL_SOCKET, SO_RCVTIMEO,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:610 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 61. C/C++ 不安全内存操作函数

- Finding ID: `ef37e798f6a7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:612`
- Scanner: rule-based-scanner

```text
perror("getsockopt");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:612 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 62. C/C++ 不安全内存操作函数

- Finding ID: `051ed452e402`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:621`
- Scanner: rule-based-scanner

```text
if (getsockopt(b->num, SOL_SOCKET, SO_RCVTIMEO,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:621 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 63. C/C++ 不安全内存操作函数

- Finding ID: `cd15c68c0c07`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:623`
- Scanner: rule-based-scanner

```text
perror("getsockopt");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:623 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 64. C/C++ 不安全内存操作函数

- Finding ID: `890093b9ef1b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:661`
- Scanner: rule-based-scanner

```text
if (getsockopt(b->num, SOL_SOCKET, SO_SNDTIMEO,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:661 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 65. C/C++ 不安全内存操作函数

- Finding ID: `ee2a405203ca`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:663`
- Scanner: rule-based-scanner

```text
perror("getsockopt");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:663 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 66. C/C++ 不安全内存操作函数

- Finding ID: `9237fab56aa0`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:672`
- Scanner: rule-based-scanner

```text
if (getsockopt(b->num, SOL_SOCKET, SO_SNDTIMEO,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:672 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 67. C/C++ 不安全内存操作函数

- Finding ID: `228df16c491b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:674`
- Scanner: rule-based-scanner

```text
perror("getsockopt");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:674 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 68. C/C++ 不安全内存操作函数

- Finding ID: `f2963e44c14c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:855`
- Scanner: rule-based-scanner

```text
ret = getsockopt(fd, IPPROTO_SCTP, SCTP_LOCAL_AUTH_CHUNKS, authchunks,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:855 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 69. C/C++ 不安全内存操作函数

- Finding ID: `a7cb7f7bd2ac`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:897`
- Scanner: rule-based-scanner

```text
ret = getsockopt(fd, IPPROTO_SCTP, SCTP_EVENTS, &event, &sockopt_len);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:897 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 70. C/C++ 不安全内存操作函数

- Finding ID: `8fc86e7cc926`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1083`
- Scanner: rule-based-scanner

```text
i = getsockopt(b->num, IPPROTO_SCTP, SCTP_EVENTS, &event,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1083 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 71. C/C++ 不安全内存操作函数

- Finding ID: `282ed1acb2f1`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1133`
- Scanner: rule-based-scanner

```text
ret = getsockopt(b->num, SOL_SOCKET, SO_RCVBUF, &optval, &optlen);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1133 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 72. C/C++ 不安全内存操作函数

- Finding ID: `2da475d13219`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1143`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_SCTP, SCTP_PARTIAL_DELIVERY_POINT,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1143 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 73. C/C++ 不安全内存操作函数

- Finding ID: `dcb0f6f9dee4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1184`
- Scanner: rule-based-scanner

```text
ii = getsockopt(b->num, IPPROTO_SCTP, SCTP_PEER_AUTH_CHUNKS,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1184 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 74. C/C++ 不安全内存操作函数

- Finding ID: `374322d3d3f2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1387`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_SCTP, SCTP_AUTH_ACTIVE_KEY, &authkeyid,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1387 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 75. C/C++ 不安全内存操作函数

- Finding ID: `68edca9ffbad`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1431`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_SCTP, SCTP_AUTH_ACTIVE_KEY, &authkeyid,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1431 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 76. C/C++ 不安全内存操作函数

- Finding ID: `a1c65ad3e470`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1467`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_SCTP, SCTP_AUTH_ACTIVE_KEY,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1467 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 77. C/C++ 不安全内存操作函数

- Finding ID: `cd44fa122f0f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1626`
- Scanner: rule-based-scanner

```text
ret = getsockopt(b->num, IPPROTO_SCTP, SCTP_EVENTS, &event, &eventsize);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1626 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 78. C/C++ 不安全内存操作函数

- Finding ID: `2db2daabba4e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_dgram.c:1697`
- Scanner: rule-based-scanner

```text
getsockopt(b->num, IPPROTO_SCTP, SCTP_EVENTS, &event,
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:1697 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 79. C/C++ 不安全内存操作函数

- Finding ID: `4bfc9107e27a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/bio/bss_log.c:284`
- Scanner: rule-based-scanner

```text
sprintf(pidbuf, "[%lu] ", GetCurrentProcessId());
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_log.c:284 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 80. C/C++ 不安全内存操作函数

- Finding ID: `bfc0725cb161`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dl.c:205`
- Scanner: rule-based-scanner

```text
strcpy(merged, filespec2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dl.c:205 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 81. C/C++ 不安全内存操作函数

- Finding ID: `a50e82851f41`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dl.c:207`
- Scanner: rule-based-scanner

```text
strcpy(&merged[spec2len + 1], filespec1);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dl.c:207 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 82. C/C++ 不安全内存操作函数

- Finding ID: `617457986aae`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dl.c:240`
- Scanner: rule-based-scanner

```text
sprintf(translated, "lib%s%s", filename, DSO_EXTENSION);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dl.c:240 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 83. C/C++ 不安全内存操作函数

- Finding ID: `84049bb44a2a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dl.c:242`
- Scanner: rule-based-scanner

```text
sprintf(translated, "%s%s", filename, DSO_EXTENSION);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dl.c:242 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 84. C/C++ 不安全内存操作函数

- Finding ID: `d91392e5e6cd`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dl.c:244`
- Scanner: rule-based-scanner

```text
sprintf(translated, "%s", filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dl.c:244 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 85. C/C++ 不安全内存操作函数

- Finding ID: `ed19327a189c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dlfcn.c:246`
- Scanner: rule-based-scanner

```text
strcpy(merged, filespec2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dlfcn.c:246 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 86. C/C++ 不安全内存操作函数

- Finding ID: `8a072d7829cc`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dlfcn.c:248`
- Scanner: rule-based-scanner

```text
strcpy(&merged[spec2len + 1], filespec1);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dlfcn.c:248 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 87. C/C++ 不安全内存操作函数

- Finding ID: `475444a58d88`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dlfcn.c:274`
- Scanner: rule-based-scanner

```text
sprintf(translated, "lib%s" DSO_EXTENSION, filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dlfcn.c:274 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 88. C/C++ 不安全内存操作函数

- Finding ID: `cbfa5a408733`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dlfcn.c:276`
- Scanner: rule-based-scanner

```text
sprintf(translated, "%s" DSO_EXTENSION, filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dlfcn.c:276 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 89. C/C++ 不安全内存操作函数

- Finding ID: `9ee5904d2d75`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_dlfcn.c:278`
- Scanner: rule-based-scanner

```text
sprintf(translated, "%s", filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_dlfcn.c:278 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 90. C/C++ 不安全内存操作函数

- Finding ID: `b20ac5d2adcf`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:188`
- Scanner: rule-based-scanner

```text
strcat(p->imagename, ext);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:188 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 91. C/C++ 不安全内存操作函数

- Finding ID: `ffd99230ef2e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:192`
- Scanner: rule-based-scanner

```text
strcat(p->imagename, sp2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:192 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 92. C/C++ 不安全内存操作函数

- Finding ID: `e02321290f61`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:296`
- Scanner: rule-based-scanner

```text
strcpy(symname_32p, symname);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:296 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 93. C/C++ 不安全内存操作函数

- Finding ID: `9608b568135a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:398`
- Scanner: rule-based-scanner

```text
strcpy(filespec1_32p, filespec1);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:398 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 94. C/C++ 不安全内存操作函数

- Finding ID: `3e62f6532e37`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:399`
- Scanner: rule-based-scanner

```text
strcpy(filespec2_32p, filespec2);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:399 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 95. C/C++ 不安全内存操作函数

- Finding ID: `650202b33c7c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:479`
- Scanner: rule-based-scanner

```text
strcat(translated, DSO_EXTENSION);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:479 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 96. C/C++ 不安全内存操作函数

- Finding ID: `e726d11baeeb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_vms.c:481`
- Scanner: rule-based-scanner

```text
strcat(translated, p);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_vms.c:481 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 97. C/C++ 不安全内存操作函数

- Finding ID: `2c691e274511`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_win32.c:342`
- Scanner: rule-based-scanner

```text
strcpy(&result[offset], "\\\\");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_win32.c:342 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 98. C/C++ 不安全内存操作函数

- Finding ID: `fc6acf7cbc05`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_win32.c:472`
- Scanner: rule-based-scanner

```text
sprintf(translated, "%s.dll", filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_win32.c:472 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 99. C/C++ 不安全内存操作函数

- Finding ID: `cc1c116d6f61`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/dso/dso_win32.c:474`
- Scanner: rule-based-scanner

```text
sprintf(translated, "%s", filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dso/dso_win32.c:474 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 100. C/C++ 不安全内存操作函数

- Finding ID: `6c6d430fe213`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/engine/eng_ctrl.c:113`
- Scanner: rule-based-scanner

```text
return strlen(strcpy(s, cdp->cmd_name));
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/engine/eng_ctrl.c:113 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 101. C/C++ 不安全内存操作函数

- Finding ID: `21883194113b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/engine/eng_ctrl.c:118`
- Scanner: rule-based-scanner

```text
return strlen(strcpy(s, cdp->cmd_desc == NULL ? int_no_description
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/engine/eng_ctrl.c:118 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 102. C/C++ 不安全内存操作函数

- Finding ID: `dc8f12d42121`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/ess/ess_lib.c:235`
- Scanner: rule-based-scanner

```text
strcpy(name, "SHA1");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ess/ess_lib.c:235 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 103. C/C++ 不安全内存操作函数

- Finding ID: `da06949bc6f8`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/ess/ess_lib.c:237`
- Scanner: rule-based-scanner

```text
strcpy(name, "SHA256");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ess/ess_lib.c:237 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 104. C/C++ 不安全内存操作函数

- Finding ID: `90ab6423cecc`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/evp/ctrl_params_translate.c:564`
- Scanner: rule-based-scanner

```text
strcpy(ctx->name_buf, "hex");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/ctrl_params_translate.c:564 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 105. C/C++ 不安全内存操作函数

- Finding ID: `fd20cf036748`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/o_str.c:29`
- Scanner: rule-based-scanner

```text
strcpy(ret, str);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/o_str.c:29 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 106. C/C++ 不安全内存操作函数

- Finding ID: `4929b8f8c1f7`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/pem/pem_lib.c:104`
- Scanner: rule-based-scanner

```text
strcpy(p, "\n");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/pem/pem_lib.c:104 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 107. C/C++ 不安全内存操作函数

- Finding ID: `41cf40aec1f4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/rand/rand_egd.c:124`
- Scanner: rule-based-scanner

```text
strcpy(addr.sun_path, path);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rand/rand_egd.c:124 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 108. C/C++ 不安全内存操作函数

- Finding ID: `1366f8d3689b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/rand/randfile.c:309`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rand/randfile.c:309 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 109. C/C++ 不安全内存操作函数

- Finding ID: `8522605e221b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/rand/randfile.c:313`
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
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rand/randfile.c:313 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 110. C/C++ 不安全内存操作函数

- Finding ID: `37e6041732ca`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/rand/randfile.c:315`
- Scanner: rule-based-scanner

```text
strcat(buf, "/");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rand/randfile.c:315 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 111. C/C++ 不安全内存操作函数

- Finding ID: `f5a494dc259a`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/rand/randfile.c:317`
- Scanner: rule-based-scanner

```text
strcat(buf, RFILE);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rand/randfile.c:317 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 112. C/C++ 不安全内存操作函数

- Finding ID: `ba8e157349b3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/s390xcap.c:682`
- Scanner: rule-based-scanner

```text
strcpy(buff, env);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/s390xcap.c:682 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 113. C/C++ 不安全内存操作函数

- Finding ID: `27448b723ff4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/siphash/siphash.c:175`
- Scanner: rule-based-scanner

```text
left = inlen & (SIPHASH_BLOCK_SIZE-1); /* gets put into leavings */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/siphash/siphash.c:175 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 114. C/C++ 不安全内存操作函数

- Finding ID: `3393e7a96654`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/trace.c:51`
- Scanner: rule-based-scanner

```text
NULL,                        /* gets */
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/trace.c:51 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 115. C/C++ 不安全内存操作函数

- Finding ID: `e0af767646f2`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/ts/ts_rsp_verify.c:380`
- Scanner: rule-based-scanner

```text
strcat(failure_text, ",");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ts/ts_rsp_verify.c:380 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 116. C/C++ 不安全内存操作函数

- Finding ID: `988cb5887f36`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/ts/ts_rsp_verify.c:383`
- Scanner: rule-based-scanner

```text
strcat(failure_text, ts_failure_info[i].text);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ts/ts_rsp_verify.c:383 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 117. C/C++ 不安全内存操作函数

- Finding ID: `b7b02aab4d4e`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `crypto/ts/ts_rsp_verify.c:388`
- Scanner: rule-based-scanner

```text
strcpy(failure_text, "unspecified");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ts/ts_rsp_verify.c:388 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 118. C/C++ 不安全内存操作函数

- Finding ID: `c2a4bcacb5ec`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `e_os.h:284`
- Scanner: rule-based-scanner

```text
struct servent *getservbyname(const char *name, const char *proto);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | e_os.h:284 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 119. C/C++ 不安全内存操作函数

- Finding ID: `d095734e1d90`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `e_os.h:342`
- Scanner: rule-based-scanner

```text
#  define getservbyname(name,proto)          getservbyname((char*)name,proto)
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | e_os.h:342 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 120. C/C++ 不安全内存操作函数

- Finding ID: `1bb4144af9de`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `fuzz/test-corpus.c:82`
- Scanner: rule-based-scanner

```text
strcpy(pathname, argv[n]);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | fuzz/test-corpus.c:82 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 121. C/C++ 不安全内存操作函数

- Finding ID: `6e367cc2d15d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `fuzz/test-corpus.c:89`
- Scanner: rule-based-scanner

```text
strcpy(pathname + dirname_len, filename);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | fuzz/test-corpus.c:89 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 122. C/C++ 不安全内存操作函数

- Finding ID: `c093bba84c2b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/internal/sockets.h:40`
- Scanner: rule-based-scanner

```text
#   define getservbyname _masked_declaration_getservbyname
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sockets.h:40 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 123. C/C++ 不安全内存操作函数

- Finding ID: `2d5ad0322bfa`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/internal/sockets.h:46`
- Scanner: rule-based-scanner

```text
#  ifdef getservbyname
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sockets.h:46 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 124. C/C++ 不安全内存操作函数

- Finding ID: `b0d7e5501dd4`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/internal/sockets.h:48`
- Scanner: rule-based-scanner

```text
#   undef getservbyname
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sockets.h:48 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 125. C/C++ 不安全内存操作函数

- Finding ID: `9f43bab4c9eb`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `include/internal/sockets.h:49`
- Scanner: rule-based-scanner

```text
struct servent *PASCAL getservbyname(const char *, const char *);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sockets.h:49 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 126. C/C++ 不安全内存操作函数

- Finding ID: `4dd65002e906`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `providers/implementations/encode_decode/decode_spki2typespki.c:87`
- Scanner: rule-based-scanner

```text
strcpy(dataname, "SM2");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/encode_decode/decode_spki2typespki.c:87 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 127. C/C++ 不安全内存操作函数

- Finding ID: `40d39b341e5f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `providers/implementations/rands/drbg_ctr.c:700`
- Scanner: rule-based-scanner

```text
strcpy(ecb + p->data_size - ecb_str_len, "ECB");
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/rands/drbg_ctr.c:700 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 128. C/C++ 不安全内存操作函数

- Finding ID: `43d289d154f3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `providers/implementations/rands/seeding/rand_vms.c:408`
- Scanner: rule-based-scanner

```text
if ((status = sys$getsyiw(EFN$C_ENF, 0, 0, SYI_items, 0, 0, 0))
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/rands/seeding/rand_vms.c:408 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 129. C/C++ 不安全内存操作函数

- Finding ID: `a62baaa4dbf3`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `providers/implementations/signature/sm2_sig.c:129`
- Scanner: rule-based-scanner

```text
strcpy(ctx->mdname, OSSL_DIGEST_NAME_SM3);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/signature/sm2_sig.c:129 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 130. C/C++ 不安全内存操作函数

- Finding ID: `be8b92e0888f`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `ssl/ssl_lib.c:2819`
- Scanner: rule-based-scanner

```text
strcpy(p, c->name);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_lib.c:2819 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 131. C/C++ 不安全内存操作函数

- Finding ID: `38889cc95b1b`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `ssl/ssl_lib.c:5525`
- Scanner: rule-based-scanner

```text
strcpy(cursor, prefix);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_lib.c:5525 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 132. C/C++ 不安全内存操作函数

- Finding ID: `4ae36753a6ef`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `ssl/ssl_lib.c:5530`
- Scanner: rule-based-scanner

```text
sprintf(cursor, "%02x", parameter_1[i]);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_lib.c:5530 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 133. C/C++ 不安全内存操作函数

- Finding ID: `b6922377254c`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `ssl/ssl_lib.c:5536`
- Scanner: rule-based-scanner

```text
sprintf(cursor, "%02x", parameter_2[i]);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_lib.c:5536 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 134. C/C++ 不安全内存操作函数

- Finding ID: `cf5a502a8587`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `ssl/statem/statem_lib.c:236`
- Scanner: rule-based-scanner

```text
strcpy((char *)tls13tbs + TLS13_TBS_START_SIZE, servercontext);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/statem/statem_lib.c:236 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 135. C/C++ 不安全内存操作函数

- Finding ID: `81cd8339903d`
- Category: Buffer Overflow
- Severity: High
- Confidence: Medium
- Location: `ssl/statem/statem_lib.c:238`
- Scanner: rule-based-scanner

```text
strcpy((char *)tls13tbs + TLS13_TBS_START_SIZE, clientcontext);
```

Scanner evidence: 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。

Recommendation: 使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.40
- Missing evidence: 缓冲区大小可由外部输入影响; 缺少边界检查; 验证缓冲区溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/statem/statem_lib.c:238 |
| 使用了不安全内存操作函数 | Supported | rule-based-scanner | 规则 `buffer-overflow-c-unsafe` 命中了高风险代码模式。 |
| 缓冲区大小可由外部输入影响 | Unknown | - | - |
| 缺少边界检查 | Unknown | - | - |
| 验证缓冲区溢出是否可利用 | Unknown | - | - |

### 136. 整数运算可能溢出

- Finding ID: `37f51ddee535`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/cmp.c:706`
- Scanner: rule-based-scanner

```text
int ret = do_X509_REQ_verify(csr, pkey, NULL /* vfyopts */);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/cmp.c:706 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 137. 整数运算可能溢出

- Finding ID: `2d717a2a9b4b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/cmp.c:1278`
- Scanner: rule-based-scanner

```text
unsigned long bak_flags = 0; /* compiler warns without init */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/cmp.c:1278 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 138. 整数运算可能溢出

- Finding ID: `ef6fa38b4251`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/cmp.c:2035`
- Scanner: rule-based-scanner

```text
int n = sk_OSSL_CMP_ITAV_num(itavs); /* itavs == NULL leads to 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/cmp.c:2035 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 139. 整数运算可能溢出

- Finding ID: `e31b3136cb79`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/cmp.c:2712`
- Scanner: rule-based-scanner

```text
int ret = 0; /* default: failure */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/cmp.c:2712 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 140. 整数运算可能溢出

- Finding ID: `74f543e0e6cb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/fipsinstall.c:82`
- Scanner: rule-based-scanner

```text
size_t outsz = *out_len;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/fipsinstall.c:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 141. 整数运算可能溢出

- Finding ID: `ad1c525c26b8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/include/s_apps.h:88`
- Scanner: rule-based-scanner

```text
int msg;                    /* copy from c_msg */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/include/s_apps.h:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 142. 整数运算可能溢出

- Finding ID: `56c1f4b79708`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/include/s_apps.h:89`
- Scanner: rule-based-scanner

```text
int debug;                  /* copy from c_debug */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/include/s_apps.h:89 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 143. 整数运算可能溢出

- Finding ID: `ea12c34cfa8c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/include/s_apps.h:90`
- Scanner: rule-based-scanner

```text
int amp;                    /* allow more groups */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/include/s_apps.h:90 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 144. 整数运算可能溢出

- Finding ID: `386c505b6fba`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/include/s_apps.h:91`
- Scanner: rule-based-scanner

```text
int strength;               /* minimal size for N */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/include/s_apps.h:91 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 145. 整数运算可能溢出

- Finding ID: `11f7d1c86688`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/app_x509.c:92`
- Scanner: rule-based-scanner

```text
int cmd = 0; /* Will get command values that make sense somehow */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/app_x509.c:92 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 146. 整数运算可能溢出

- Finding ID: `e4dfcc1a509d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/apps.c:802`
- Scanner: rule-based-scanner

```text
int was_NULL = *certs == NULL;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/apps.c:802 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 147. 整数运算可能溢出

- Finding ID: `ce268a702816`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/apps.c:821`
- Scanner: rule-based-scanner

```text
int was_NULL = *crls == NULL;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/apps.c:821 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 148. 整数运算可能溢出

- Finding ID: `51e27c265f5a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/apps.c:2249`
- Scanner: rule-based-scanner

```text
int disabled = ASN1_STRING_length(data) <= 2; /* config said "none" */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/apps.c:2249 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 149. 整数运算可能溢出

- Finding ID: `9fba88880e02`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/cmp_mock_srv.c:25`
- Scanner: rule-based-scanner

```text
int sendError;             /* send error response also on valid requests */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/cmp_mock_srv.c:25 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 150. 整数运算可能溢出

- Finding ID: `67c9c06a842d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/cmp_mock_srv.c:27`
- Scanner: rule-based-scanner

```text
int certReqId;             /* id of last ir/cr/kur, used for polling */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/cmp_mock_srv.c:27 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 151. 整数运算可能溢出

- Finding ID: `2b332f9a9e4f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/cmp_mock_srv.c:28`
- Scanner: rule-based-scanner

```text
int pollCount;             /* number of polls before actual cert response */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/cmp_mock_srv.c:28 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 152. 整数运算可能溢出

- Finding ID: `e2e9d245fa6f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/cmp_mock_srv.c:29`
- Scanner: rule-based-scanner

```text
int curr_pollCount;        /* number of polls so far for current request */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/cmp_mock_srv.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 153. 整数运算可能溢出

- Finding ID: `ef5ddcd7596d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/cmp_mock_srv.c:30`
- Scanner: rule-based-scanner

```text
int checkAfterTime;        /* time the client should wait between polling */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/cmp_mock_srv.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 154. 整数运算可能溢出

- Finding ID: `739f6ba48a3e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/engine_loader.c:41`
- Scanner: rule-based-scanner

```text
int loaded;                  /* 0 = key not loaded yet, 1 = key loaded */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/engine_loader.c:41 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 155. 整数运算可能溢出

- Finding ID: `619c3d2c280f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/http_server.c:43`
- Scanner: rule-based-scanner

```text
int multi = 0; /* run multiple responder processes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/http_server.c:43 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 156. 整数运算可能溢出

- Finding ID: `545f3746e70f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/s_cb.c:1147`
- Scanner: rule-based-scanner

```text
size_t outlen = 2 * len + 1;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/s_cb.c:1147 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 157. 整数运算可能溢出

- Finding ID: `db67712de073`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/lib/s_cb.c:1462`
- Scanner: rule-based-scanner

```text
int raw_sig_code = (salg[0] << 8) + salg[1]; /* always big endian (msb, lsb) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/lib/s_cb.c:1462 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 158. 整数运算可能溢出

- Finding ID: `dcaaa9269ac6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/list.c:373`
- Scanner: rule-based-scanner

```text
int ret = OPENSSL_strcasecmp(EVP_RAND_get0_name(*a), EVP_RAND_get0_name(*b));
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/list.c:373 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 159. 整数运算可能溢出

- Finding ID: `b93828fa2261`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/passwd.c:107`
- Scanner: rule-based-scanner

```text
size_t pw_maxlen = 256; /* arbitrary limit, should be enough for most
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/passwd.c:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 160. 整数运算可能溢出

- Finding ID: `60e3772009eb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/passwd.c:521`
- Scanner: rule-based-scanner

```text
unsigned int rounds = ROUNDS_DEFAULT;        /* Default */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/passwd.c:521 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 161. 整数运算可能溢出

- Finding ID: `76114a105e8e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/req.c:1624`
- Scanner: rule-based-scanner

```text
int pkey_id = get_legacy_pkey_id(app_get0_libctx(), *pkeytype,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/req.c:1624 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 162. 整数运算可能溢出

- Finding ID: `65890bde1372`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/s_server.c:72`
- Scanner: rule-based-scanner

```text
static const int bufsize = 16 * 1024;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/s_server.c:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 163. 整数运算可能溢出

- Finding ID: `d8ed20cde5ba`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/s_server.c:1037`
- Scanner: rule-based-scanner

```text
int s_server_session_id_context = 1; /* anything will do */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/s_server.c:1037 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 164. 整数运算可能溢出

- Finding ID: `2b365b697abe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/speed.c:102`
- Scanner: rule-based-scanner

```text
static int mr = 0;  /* machine-readeable output format to merge fork results */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/speed.c:102 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 165. 整数运算可能溢出

- Finding ID: `ead64979c291`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/speed.c:1264`
- Scanner: rule-based-scanner

```text
size_t sigsize; /* only used for EdDSA curves */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/speed.c:1264 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 166. 整数运算可能溢出

- Finding ID: `db14edbda381`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `apps/x509.c:279`
- Scanner: rule-based-scanner

```text
int days = UNSET_DAYS; /* not explicitly set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | apps/x509.c:279 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 167. 整数运算可能溢出

- Finding ID: `6fa37964d9a2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/LPdir_unix.c:114`
- Scanner: rule-based-scanner

```text
int save_errno = errno; /* Probably not needed, but I'm paranoid */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_unix.c:114 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 168. 整数运算可能溢出

- Finding ID: `27a6cef08ca3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/LPdir_unix.c:155`
- Scanner: rule-based-scanner

```text
int ret = closedir((*ctx)->dir);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_unix.c:155 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 169. 整数运算可能溢出

- Finding ID: `72f54c67bdcd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/LPdir_vms.c:194`
- Scanner: rule-based-scanner

```text
int status = lib$find_file_end(&(*ctx)->VMS_context);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/LPdir_vms.c:194 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 170. 整数运算可能溢出

- Finding ID: `4e06ba557b45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/asn1/asn_mime.c:994`
- Scanner: rule-based-scanner

```text
int len = *plen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/asn1/asn_mime.c:994 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 171. 整数运算可能溢出

- Finding ID: `60cec755b3f4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/asn1/i2d_evp.c:51`
- Scanner: rule-based-scanner

```text
int pp_was_NULL = (pp == NULL || *pp == NULL);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/asn1/i2d_evp.c:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 172. 整数运算可能溢出

- Finding ID: `e56fc270342e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bf/bf_cfb64.c:30`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bf/bf_cfb64.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 173. 整数运算可能溢出

- Finding ID: `dcb1a5d21bc1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bf/bf_ofb64.c:29`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bf/bf_ofb64.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 174. 整数运算可能溢出

- Finding ID: `bec43457455e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bf_lbuf.c:52`
- Scanner: rule-based-scanner

```text
int obuf_size;              /* how big is the output buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bf_lbuf.c:52 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 175. 整数运算可能溢出

- Finding ID: `3b37a3c1041c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bf_lbuf.c:53`
- Scanner: rule-based-scanner

```text
int obuf_len;               /* how many bytes are in it */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bf_lbuf.c:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 176. 整数运算可能溢出

- Finding ID: `446dcb7e951a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bf_prefix.c:47`
- Scanner: rule-based-scanner

```text
unsigned int indent;       /* Indentation amount, given by user */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bf_prefix.c:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 177. 整数运算可能溢出

- Finding ID: `0f9f82411409`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bf_prefix.c:49`
- Scanner: rule-based-scanner

```text
int linestart;             /* flag to indicate we're at the line start */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bf_prefix.c:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 178. 整数运算可能溢出

- Finding ID: `c497bdbfc37b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_addr.c:655`
- Scanner: rule-based-scanner

```text
int ret = 0;                 /* Assume failure */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_addr.c:655 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 179. 整数运算可能溢出

- Finding ID: `3259f99951b4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_lib.c:941`
- Scanner: rule-based-scanner

```text
int do_retry = BIO_should_retry(bio); /* may be 1 only if !blocking */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_lib.c:941 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 180. 整数运算可能溢出

- Finding ID: `7e5b934aef54`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:105`
- Scanner: rule-based-scanner

```text
int ibuf_size;              /* how big is the input buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:105 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 181. 整数运算可能溢出

- Finding ID: `60ef13aeff7b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:106`
- Scanner: rule-based-scanner

```text
int obuf_size;              /* how big is the output buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 182. 整数运算可能溢出

- Finding ID: `c5826616b85d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:108`
- Scanner: rule-based-scanner

```text
int ibuf_len;               /* how many bytes are in it */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:108 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 183. 整数运算可能溢出

- Finding ID: `ebb6497f465b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:109`
- Scanner: rule-based-scanner

```text
int ibuf_off;               /* write/read offset */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:109 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 184. 整数运算可能溢出

- Finding ID: `fdd2b803b2fd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:111`
- Scanner: rule-based-scanner

```text
int obuf_len;               /* how many bytes are in it */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 185. 整数运算可能溢出

- Finding ID: `5d7faaac8ed9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:112`
- Scanner: rule-based-scanner

```text
int obuf_off;               /* write/read offset */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:112 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 186. 整数运算可能溢出

- Finding ID: `995fcc05cb99`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bio_local.h:126`
- Scanner: rule-based-scanner

```text
int flags;                  /* extra storage */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bio_local.h:126 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 187. 整数运算可能溢出

- Finding ID: `94a8975b037b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_acpt.c:21`
- Scanner: rule-based-scanner

```text
int bind_mode;     /* Socket mode for BIO_listen */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_acpt.c:21 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 188. 整数运算可能溢出

- Finding ID: `9f87c37e6738`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_acpt.c:22`
- Scanner: rule-based-scanner

```text
int accepted_mode; /* Socket mode for BIO_accept (set on accepted sock) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_acpt.c:22 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 189. 整数运算可能溢出

- Finding ID: `f59ea631b3f0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_bio.c:64`
- Scanner: rule-based-scanner

```text
int closed;                 /* valid iff peer != NULL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_bio.c:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 190. 整数运算可能溢出

- Finding ID: `8458b1b96c29`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_bio.c:65`
- Scanner: rule-based-scanner

```text
size_t len;                 /* valid iff buf != NULL; 0 if peer == NULL */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_bio.c:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 191. 整数运算可能溢出

- Finding ID: `575d296fdbac`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_bio.c:66`
- Scanner: rule-based-scanner

```text
size_t offset;              /* valid iff buf != NULL; 0 if len == 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_bio.c:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 192. 整数运算可能溢出

- Finding ID: `a209a1904df6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_bio.c:69`
- Scanner: rule-based-scanner

```text
size_t request;             /* valid iff peer != NULL; 0 if len != 0,
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_bio.c:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 193. 整数运算可能溢出

- Finding ID: `5a3b05d88727`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_dgram.c:276`
- Scanner: rule-based-scanner

```text
int timeout = data->socket_timeout.tv_sec * 1000 +
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:276 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 194. 整数运算可能溢出

- Finding ID: `1abf05f3f30d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_dgram.c:587`
- Scanner: rule-based-scanner

```text
int timeout = tv->tv_sec * 1000 + tv->tv_usec / 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:587 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 195. 整数运算可能溢出

- Finding ID: `4bb8f2247b4b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bio/bss_dgram.c:638`
- Scanner: rule-based-scanner

```text
int timeout = tv->tv_sec * 1000 + tv->tv_usec / 1000;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bio/bss_dgram.c:638 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 196. 整数运算可能溢出

- Finding ID: `68644bd86a7a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_exp.c:817`
- Scanner: rule-based-scanner

```text
int stride = 5 * (6 - (top / 16 - 1)); /* multiple of 5, but less
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_exp.c:817 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 197. 整数运算可能溢出

- Finding ID: `6f992fc0d153`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_gf2m.c:625`
- Scanner: rule-based-scanner

```text
int vbits = BN_num_bits(v); /* v is copy of p */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_gf2m.c:625 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 198. 整数运算可能溢出

- Finding ID: `d8455157db85`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_kron.c:20`
- Scanner: rule-based-scanner

```text
int ret = -2;               /* avoid 'uninitialized' warning */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_kron.c:20 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 199. 整数运算可能溢出

- Finding ID: `2b4e68147ad7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_local.h:228`
- Scanner: rule-based-scanner

```text
int top;                    /* Index of last used d +1. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_local.h:228 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 200. 整数运算可能溢出

- Finding ID: `8bc9eedf5acb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_local.h:230`
- Scanner: rule-based-scanner

```text
int dmax;                   /* Size of the d array. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_local.h:230 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 201. 整数运算可能溢出

- Finding ID: `1ba64451c13e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_local.h:231`
- Scanner: rule-based-scanner

```text
int neg;                    /* one if the number is negative */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_local.h:231 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 202. 整数运算可能溢出

- Finding ID: `68c86e65489e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_local.h:237`
- Scanner: rule-based-scanner

```text
int ri;                     /* number of bits in R */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_local.h:237 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 203. 整数运算可能溢出

- Finding ID: `ad49d00ec4e0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/bn_local.h:263`
- Scanner: rule-based-scanner

```text
unsigned int ver;           /* To handle binary (in)compatibility */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/bn_local.h:263 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 204. 整数运算可能溢出

- Finding ID: `98b3ff349b3f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/bn/rsaz_exp_x2.c:137`
- Scanner: rule-based-scanner

```text
int coeff_pow = 4 * (DIGIT_SIZE * exp_digits - factor_size);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/bn/rsaz_exp_x2.c:137 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 205. 整数运算可能溢出

- Finding ID: `0f9353a7eec8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cast/c_cfb64.c:30`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cast/c_cfb64.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 206. 整数运算可能溢出

- Finding ID: `1e375d3cf9eb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cast/c_ofb64.c:29`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cast/c_ofb64.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 207. 整数运算可能溢出

- Finding ID: `ba9bc0ef30e9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_client.c:37`
- Scanner: rule-based-scanner

```text
int rcvd_type = OSSL_CMP_MSG_get_bodytype(rep /* may be NULL */);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_client.c:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 208. 整数运算可能溢出

- Finding ID: `cb83660c8823`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_client.c:318`
- Scanner: rule-based-scanner

```text
const int exp = 5; /* expected max time per msg round trip */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_client.c:318 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 209. 整数运算可能溢出

- Finding ID: `eefa4d3eb7b5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_client.c:534`
- Scanner: rule-based-scanner

```text
int fail_info = 0; /* no failure */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_client.c:534 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 210. 整数运算可能溢出

- Finding ID: `f434344e3f86`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:49`
- Scanner: rule-based-scanner

```text
int keep_alive; /* persistent connection: 0=no, 1=prefer, 2=require */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 211. 整数运算可能溢出

- Finding ID: `5795b8c16e0a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:50`
- Scanner: rule-based-scanner

```text
int msg_timeout; /* max seconds to wait for each CMP message round trip */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 212. 整数运算可能溢出

- Finding ID: `4fe6c47f4f99`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:51`
- Scanner: rule-based-scanner

```text
int total_timeout; /* max number of seconds an enrollment may take, incl. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 213. 整数运算可能溢出

- Finding ID: `1e09d2727479`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:69`
- Scanner: rule-based-scanner

```text
int ignore_keyusage; /* ignore key usage entry when validating certs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 214. 整数运算可能溢出

- Finding ID: `85c7af2085c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:77`
- Scanner: rule-based-scanner

```text
int unprotectedSend; /* send unprotected PKI messages */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 215. 整数运算可能溢出

- Finding ID: `2cb4ed8d47be`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:84`
- Scanner: rule-based-scanner

```text
size_t pbm_slen; /* salt length, currently fixed to 16 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:84 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 216. 整数运算可能溢出

- Finding ID: `c96881e10357`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:86`
- Scanner: rule-based-scanner

```text
int pbm_itercnt; /* OWF iteration count, currently fixed to 500 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 217. 整数运算可能溢出

- Finding ID: `27854815383a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:87`
- Scanner: rule-based-scanner

```text
int pbm_mac; /* NID of MAC algorithm, default: HMAC-SHA1 as per RFC 4210 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:87 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 218. 整数运算可能溢出

- Finding ID: `a214879b288c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:97`
- Scanner: rule-based-scanner

```text
int implicitConfirm; /* set implicitConfirm in IR/KUR/CR messages */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:97 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 219. 整数运算可能溢出

- Finding ID: `71089066c99c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:98`
- Scanner: rule-based-scanner

```text
int disableConfirm; /* disable certConf in IR/KUR/CR for broken servers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:98 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 220. 整数运算可能溢出

- Finding ID: `d17350d09ff8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:103`
- Scanner: rule-based-scanner

```text
int newPkey_priv; /* flag indicating if newPkey contains private key */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 221. 整数运算可能溢出

- Finding ID: `a14d37d5eacf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:105`
- Scanner: rule-based-scanner

```text
int days; /* Number of days new certificates are asked to be valid for */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:105 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 222. 整数运算可能溢出

- Finding ID: `5b2cedbcb21f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:113`
- Scanner: rule-based-scanner

```text
int popoMethod; /* Proof-of-possession mechanism; default: signature */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:113 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 223. 整数运算可能溢出

- Finding ID: `8a7ab4c95b1e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:118`
- Scanner: rule-based-scanner

```text
int revocationReason; /* revocation reason code to be included in RR */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:118 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 224. 整数运算可能溢出

- Finding ID: `cc31796ca672`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:122`
- Scanner: rule-based-scanner

```text
int status; /* PKIStatus of last received IP/CP/KUP/RP/error or -1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:122 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 225. 整数运算可能溢出

- Finding ID: `0a8fa24cc80e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_local.h:124`
- Scanner: rule-based-scanner

```text
int failInfoCode; /* failInfoCode of last received IP/CP/KUP/error, or -1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_local.h:124 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 226. 整数运算可能溢出

- Finding ID: `74670a58d2fa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_msg.c:133`
- Scanner: rule-based-scanner

```text
int idx = X509v3_get_ext_by_OBJ(*target, obj, -1);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_msg.c:133 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 227. 整数运算可能溢出

- Finding ID: `9f4451189ddd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_server.c:35`
- Scanner: rule-based-scanner

```text
int sendUnprotectedErrors; /* Send error and rejection msgs unprotected */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_server.c:35 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 228. 整数运算可能溢出

- Finding ID: `5fadcb509ad1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_server.c:36`
- Scanner: rule-based-scanner

```text
int acceptUnprotected;     /* Accept requests with no/invalid prot. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_server.c:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 229. 整数运算可能溢出

- Finding ID: `94d33a27b476`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_server.c:37`
- Scanner: rule-based-scanner

```text
int acceptRAVerified;      /* Accept ir/cr/kur with POPO RAVerified */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_server.c:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 230. 整数运算可能溢出

- Finding ID: `b790033a6cf6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cmp/cmp_server.c:38`
- Scanner: rule-based-scanner

```text
int grantImplicitConfirm;  /* Grant implicit confirmation if requested */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cmp/cmp_server.c:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 231. 整数运算可能溢出

- Finding ID: `2aeb757edf8b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/cms/cms_att.c:39`
- Scanner: rule-based-scanner

```text
int nid;   /* The attribute id */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/cms/cms_att.c:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 232. 整数运算可能溢出

- Finding ID: `08afb5ef4f9a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/comp/c_zlib.c:273`
- Scanner: rule-based-scanner

```text
int ibufsize;               /* Buffer size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/comp/c_zlib.c:273 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 233. 整数运算可能溢出

- Finding ID: `2000d07023bc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/comp/c_zlib.c:276`
- Scanner: rule-based-scanner

```text
int obufsize;               /* Output buffer size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/comp/c_zlib.c:276 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 234. 整数运算可能溢出

- Finding ID: `d8062d1b9fff`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/comp/c_zlib.c:278`
- Scanner: rule-based-scanner

```text
int ocount;                 /* Amount of data in output buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/comp/c_zlib.c:278 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 235. 整数运算可能溢出

- Finding ID: `b290751b9391`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/comp/c_zlib.c:279`
- Scanner: rule-based-scanner

```text
int odone;                  /* deflate EOF */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/comp/c_zlib.c:279 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 236. 整数运算可能溢出

- Finding ID: `b28f3e554412`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/comp/c_zlib.c:280`
- Scanner: rule-based-scanner

```text
int comp_level;             /* Compression level to use */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/comp/c_zlib.c:280 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 237. 整数运算可能溢出

- Finding ID: `04326b9756ac`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/comp/comp_local.h:11`
- Scanner: rule-based-scanner

```text
int type;                   /* NID for compression library */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/comp/comp_local.h:11 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 238. 整数运算可能溢出

- Finding ID: `a01ceac38808`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/conf/conf_def.c:947`
- Scanner: rule-based-scanner

```text
int q = *p;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/conf/conf_def.c:947 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 239. 整数运算可能溢出

- Finding ID: `cd988ca49c1c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/conf/conf_def.c:965`
- Scanner: rule-based-scanner

```text
int q = *p;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/conf/conf_def.c:965 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 240. 整数运算可能溢出

- Finding ID: `53cfd111d44a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/conf/conf_lib.c:355`
- Scanner: rule-based-scanner

```text
const int d = to_int(conf, *str);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/conf/conf_lib.c:355 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 241. 整数运算可能溢出

- Finding ID: `aecd27d90b78`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/core_algorithm.c:18`
- Scanner: rule-based-scanner

```text
int operation_id;            /* May be zero for finding them all */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/core_algorithm.c:18 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 242. 整数运算可能溢出

- Finding ID: `ed281f01cec8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/core_algorithm.c:116`
- Scanner: rule-based-scanner

```text
int no_store = 0;        /* Assume caching is ok */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/core_algorithm.c:116 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 243. 整数运算可能溢出

- Finding ID: `0d46d45ab13e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/core_namemap.c:39`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int max_number;     /* Current max number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/core_namemap.c:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 244. 整数运算可能溢出

- Finding ID: `22a65fa76b82`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/core_namemap.c:218`
- Scanner: rule-based-scanner

```text
size_t idx;                  /* Countdown */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/core_namemap.c:218 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 245. 整数运算可能溢出

- Finding ID: `3f760bb4b5da`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/crmf/crmf_lib.c:616`
- Scanner: rule-based-scanner

```text
size_t eksize = 0; /* size of decrypted symmetric encryption key */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/crmf/crmf_lib.c:616 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 246. 整数运算可能溢出

- Finding ID: `6937dbdb611e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/crmf/crmf_lib.c:618`
- Scanner: rule-based-scanner

```text
int cikeysize = 0; /* key size from cipher */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/crmf/crmf_lib.c:618 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 247. 整数运算可能溢出

- Finding ID: `5d9c21130b63`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ctype.c:254`
- Scanner: rule-based-scanner

```text
const int max = sizeof(ctype_char_map) / sizeof(*ctype_char_map);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ctype.c:254 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 248. 整数运算可能溢出

- Finding ID: `530888e33fee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/des/cfb64ede.c:31`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/des/cfb64ede.c:31 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 249. 整数运算可能溢出

- Finding ID: `f79c39b29306`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/des/cfb64enc.c:30`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/des/cfb64enc.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 250. 整数运算可能溢出

- Finding ID: `2ef23f9ab82b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/des/ofb64ede.c:29`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/des/ofb64ede.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 251. 整数运算可能溢出

- Finding ID: `3611c7e25379`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/des/ofb64enc.c:28`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/des/ofb64enc.c:28 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 252. 整数运算可能溢出

- Finding ID: `41cd1241adcd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/dh/dh_local.h:40`
- Scanner: rule-based-scanner

```text
size_t dirty_cnt; /* If any key material changes, increment this */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dh/dh_local.h:40 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 253. 整数运算可能溢出

- Finding ID: `967def4220e4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/dsa/dsa_local.h:38`
- Scanner: rule-based-scanner

```text
size_t dirty_cnt; /* If any key material changes, increment this */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dsa/dsa_local.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 254. 整数运算可能溢出

- Finding ID: `1d09778debf1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/dsa/dsa_pmeth.c:29`
- Scanner: rule-based-scanner

```text
int nbits;                  /* size of p in bits (default: 2048) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dsa/dsa_pmeth.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 255. 整数运算可能溢出

- Finding ID: `fdb5ad996c7e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/dsa/dsa_pmeth.c:30`
- Scanner: rule-based-scanner

```text
int qbits;                  /* size of q in bits (default: 224) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/dsa/dsa_pmeth.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 256. 整数运算可能溢出

- Finding ID: `1fcdb560d809`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/curve448/curve448.c:252`
- Scanner: rule-based-scanner

```text
unsigned int bit = (i - 1) + s * (k + j * t);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/curve448/curve448.c:252 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 257. 整数运算可能溢出

- Finding ID: `1184766717d0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/curve448/curve448.c:558`
- Scanner: rule-based-scanner

```text
int position = table_size - 1; /* at the end */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/curve448/curve448.c:558 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 258. 整数运算可能溢出

- Finding ID: `85aa5ddc544a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_curve.c:29`
- Scanner: rule-based-scanner

```text
unsigned int cofactor;      /* promoted to BN_ULONG */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_curve.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 259. 整数运算可能溢出

- Finding ID: `1b195b5e0314`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_local.h:47`
- Scanner: rule-based-scanner

```text
int field_type;             /* a NID */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_local.h:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 260. 整数运算可能溢出

- Finding ID: `e48351389b61`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_local.h:214`
- Scanner: rule-based-scanner

```text
int curve_name;             /* optional NID for named curve */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_local.h:214 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 261. 整数运算可能溢出

- Finding ID: `08d71607d076`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_local.h:215`
- Scanner: rule-based-scanner

```text
int asn1_flag;              /* flag to control the asn1 encoding */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_local.h:215 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 262. 整数运算可能溢出

- Finding ID: `336401410be9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_local.h:216`
- Scanner: rule-based-scanner

```text
int decoded_from_explicit_params; /* set if decoded from explicit
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_local.h:216 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 263. 整数运算可能溢出

- Finding ID: `367770c9019d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_local.h:306`
- Scanner: rule-based-scanner

```text
size_t dirty_cnt; /* If any key material changes, increment this */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_local.h:306 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 264. 整数运算可能溢出

- Finding ID: `4750ae35610b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_local.h:321`
- Scanner: rule-based-scanner

```text
int Z_is_one;               /* enable optimized point arithmetics for
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_local.h:321 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 265. 整数运算可能溢出

- Finding ID: `2e9f48f2894e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_mult.c:39`
- Scanner: rule-based-scanner

```text
size_t blocksize;           /* block size for wNAF splitting */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_mult.c:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 266. 整数运算可能溢出

- Finding ID: `c4c545a42ec6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_mult.c:40`
- Scanner: rule-based-scanner

```text
size_t numblocks;           /* max. number of blocks for which we have
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_mult.c:40 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 267. 整数运算可能溢出

- Finding ID: `99df10e9c6ce`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_mult.c:42`
- Scanner: rule-based-scanner

```text
size_t w;                   /* window size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_mult.c:42 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 268. 整数运算可能溢出

- Finding ID: `33c5cd3b4559`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_mult.c:46`
- Scanner: rule-based-scanner

```text
size_t num;                 /* numblocks * 2^(w-1) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_mult.c:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 269. 整数运算可能溢出

- Finding ID: `726bfe948b2c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_mult.c:417`
- Scanner: rule-based-scanner

```text
size_t blocksize = 0, numblocks = 0; /* for wNAF splitting */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_mult.c:417 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 270. 整数运算可能溢出

- Finding ID: `0e72c78e0ecf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ec_mult.c:433`
- Scanner: rule-based-scanner

```text
int num_scalar = 0;         /* flag: will be set to 1 if 'scalar' must be
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ec_mult.c:433 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 271. 整数运算可能溢出

- Finding ID: `7e219025decb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ec/ecp_nistz256.c:69`
- Scanner: rule-based-scanner

```text
size_t w;                   /* Window size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ec/ecp_nistz256.c:69 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 272. 整数运算可能溢出

- Finding ID: `a5387a89f8f0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/encode_decode/decoder_lib.c:480`
- Scanner: rule-based-scanner

```text
size_t depth = 0; /* Counts the number of iterations */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/encode_decode/decoder_lib.c:480 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 273. 整数运算可能溢出

- Finding ID: `3b9af477b6c7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/encode_decode/decoder_lib.c:481`
- Scanner: rule-based-scanner

```text
size_t count; /* Calculates how many were added in each iteration */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/encode_decode/decoder_lib.c:481 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 274. 整数运算可能溢出

- Finding ID: `292cf61a4f79`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/encode_decode/decoder_lib.c:833`
- Scanner: rule-based-scanner

```text
int n_i_s_was_set = 0;   /* We don't care here */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/encode_decode/decoder_lib.c:833 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 275. 整数运算可能溢出

- Finding ID: `7bab86902847`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/encode_decode/decoder_meth.c:90`
- Scanner: rule-based-scanner

```text
int id;                      /* For get_decoder_from_store() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/encode_decode/decoder_meth.c:90 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 276. 整数运算可能溢出

- Finding ID: `15545f8db8f0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/encode_decode/encoder_lib.c:31`
- Scanner: rule-based-scanner

```text
int level;                   /* Recursion level */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/encode_decode/encoder_lib.c:31 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 277. 整数运算可能溢出

- Finding ID: `8227796ee270`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/encode_decode/encoder_meth.c:90`
- Scanner: rule-based-scanner

```text
int id;                      /* For get_encoder_from_store() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/encode_decode/encoder_meth.c:90 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 278. 使用弱加密算法或不安全哈希

- Finding ID: `153512570622`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/engine/eng_openssl.c:226`
- Scanner: rule-based-scanner

```text
RC4(&test(ctx)->ks, inl, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/engine/eng_openssl.c:226 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 279. 整数运算可能溢出

- Finding ID: `0fdc9879be41`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/bio_b64.c:36`
- Scanner: rule-based-scanner

```text
int tmp_len;                /* used to find the start when decoding */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/bio_b64.c:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 280. 整数运算可能溢出

- Finding ID: `f2c60be9f166`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/bio_b64.c:37`
- Scanner: rule-based-scanner

```text
int tmp_nl;                 /* If true, scan until '\n' */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/bio_b64.c:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 281. 整数运算可能溢出

- Finding ID: `128348af041e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/bio_b64.c:39`
- Scanner: rule-based-scanner

```text
int start;                  /* have we started decoding yet? */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/bio_b64.c:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 282. 整数运算可能溢出

- Finding ID: `ea90358503fc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/bio_enc.c:34`
- Scanner: rule-based-scanner

```text
int ok;                     /* bad decrypt */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/bio_enc.c:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 283. 整数运算可能溢出

- Finding ID: `17ea28d764bc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/bio_ok.c:106`
- Scanner: rule-based-scanner

```text
int blockout;               /* output block is ready */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/bio_ok.c:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 284. 整数运算可能溢出

- Finding ID: `af78ab42e8b6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/bio_ok.c:107`
- Scanner: rule-based-scanner

```text
int sigio;                  /* must process signature */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/bio_ok.c:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 285. 整数运算可能溢出

- Finding ID: `3a439907a525`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/ctrl_params_translate.c:237`
- Scanner: rule-based-scanner

```text
int keytype1;    /* The EVP_PKEY_XXX type, i.e. NIDs. #legacy */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/ctrl_params_translate.c:237 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 286. 整数运算可能溢出

- Finding ID: `3936029f9c12`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/ctrl_params_translate.c:238`
- Scanner: rule-based-scanner

```text
int keytype2;    /* Another EVP_PKEY_XXX type, used for aliases */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/ctrl_params_translate.c:238 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 287. 整数运算可能溢出

- Finding ID: `21cae4247cc5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/ctrl_params_translate.c:239`
- Scanner: rule-based-scanner

```text
int optype;      /* The operation type */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/ctrl_params_translate.c:239 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 288. 整数运算可能溢出

- Finding ID: `b79a58ba72a7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/ctrl_params_translate.c:259`
- Scanner: rule-based-scanner

```text
int ctrl_num;            /* EVP_PKEY_CTRL_xxx */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/ctrl_params_translate.c:259 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 289. 整数运算可能溢出

- Finding ID: `207e5f7dfb77`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:49`
- Scanner: rule-based-scanner

```text
int key_set;                /* Set if key initialised */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 290. 整数运算可能溢出

- Finding ID: `8cd52e56f5d5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:50`
- Scanner: rule-based-scanner

```text
int iv_set;                 /* Set if an iv is set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 291. 整数运算可能溢出

- Finding ID: `f97aca909679`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:53`
- Scanner: rule-based-scanner

```text
int ivlen;                  /* IV length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 292. 整数运算可能溢出

- Finding ID: `4c0631e1a201`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:55`
- Scanner: rule-based-scanner

```text
int iv_gen;                 /* It is OK to generate IVs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:55 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 293. 整数运算可能溢出

- Finding ID: `10bb260a5e9d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:56`
- Scanner: rule-based-scanner

```text
int iv_gen_rand;            /* No IV was specified, so generate a rand IV */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 294. 整数运算可能溢出

- Finding ID: `35ea0206473f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:57`
- Scanner: rule-based-scanner

```text
int tls_aad_len;            /* TLS AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 295. 整数运算可能溢出

- Finding ID: `587195a0b19a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:85`
- Scanner: rule-based-scanner

```text
int key_set;                /* Set if key initialised */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:85 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 296. 整数运算可能溢出

- Finding ID: `06f30009e53f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:86`
- Scanner: rule-based-scanner

```text
int iv_set;                 /* Set if an iv is set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 297. 整数运算可能溢出

- Finding ID: `1e1b4c30e86f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:87`
- Scanner: rule-based-scanner

```text
int tag_set;                /* Set if tag is valid */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:87 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 298. 整数运算可能溢出

- Finding ID: `fa09679b8efb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:88`
- Scanner: rule-based-scanner

```text
int len_set;                /* Set if message length set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 299. 整数运算可能溢出

- Finding ID: `2cf645736516`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:90`
- Scanner: rule-based-scanner

```text
int tls_aad_len;            /* TLS AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:90 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 300. 整数运算可能溢出

- Finding ID: `fb36f0be8ffb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:105`
- Scanner: rule-based-scanner

```text
int key_set;                /* Set if key initialised */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:105 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 301. 整数运算可能溢出

- Finding ID: `a84c6c3b1edf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:106`
- Scanner: rule-based-scanner

```text
int iv_set;                 /* Set if an iv is set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 302. 整数运算可能溢出

- Finding ID: `c476e85b9894`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:114`
- Scanner: rule-based-scanner

```text
int ivlen;                  /* IV length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:114 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 303. 整数运算可能溢出

- Finding ID: `19f234e21c63`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:271`
- Scanner: rule-based-scanner

```text
const int bits = bytes * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:271 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 304. 整数运算可能溢出

- Finding ID: `d9094a249fcc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:553`
- Scanner: rule-based-scanner

```text
int bits = EVP_CIPHER_CTX_get_key_length(ctx) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:553 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 305. 整数运算可能溢出

- Finding ID: `756ac0389234`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:607`
- Scanner: rule-based-scanner

```text
const int bits = bytes * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:607 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 306. 整数运算可能溢出

- Finding ID: `f28082fbeca7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:676`
- Scanner: rule-based-scanner

```text
int bits = EVP_CIPHER_CTX_get_key_length(ctx) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:676 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 307. 整数运算可能溢出

- Finding ID: `ce5e319f6310`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes.c:3138`
- Scanner: rule-based-scanner

```text
const int bits = bytes * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes.c:3138 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 308. 整数运算可能溢出

- Finding ID: `ee3019a53c13`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes_cbc_hmac_sha1.c:34`
- Scanner: rule-based-scanner

```text
size_t payload_length;      /* AAD length in decrypt case */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes_cbc_hmac_sha1.c:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 309. 整数运算可能溢出

- Finding ID: `34190ac44c9e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes_cbc_hmac_sha1.c:413`
- Scanner: rule-based-scanner

```text
size_t plen = key->payload_length, iv = 0, /* explicit IV in TLS 1.1 and
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes_cbc_hmac_sha1.c:413 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 310. 整数运算可能溢出

- Finding ID: `afb97bb739a1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes_cbc_hmac_sha256.c:34`
- Scanner: rule-based-scanner

```text
size_t payload_length;      /* AAD length in decrypt case */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes_cbc_hmac_sha256.c:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 311. 整数运算可能溢出

- Finding ID: `c6e79f2e920c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aes_cbc_hmac_sha256.c:428`
- Scanner: rule-based-scanner

```text
size_t plen = key->payload_length, iv = 0, /* explicit IV in TLS 1.1 and
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aes_cbc_hmac_sha256.c:428 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 312. 整数运算可能溢出

- Finding ID: `c00355073f04`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:34`
- Scanner: rule-based-scanner

```text
int key_set;                /* Set if key initialised */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 313. 整数运算可能溢出

- Finding ID: `0f4f7c46bb2e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:35`
- Scanner: rule-based-scanner

```text
int iv_set;                 /* Set if an iv is set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:35 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 314. 整数运算可能溢出

- Finding ID: `1b4cd210015e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:38`
- Scanner: rule-based-scanner

```text
int ivlen;                  /* IV length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 315. 整数运算可能溢出

- Finding ID: `29a70bcc29de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:40`
- Scanner: rule-based-scanner

```text
int iv_gen;                 /* It is OK to generate IVs */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:40 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 316. 整数运算可能溢出

- Finding ID: `fef52e701add`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:41`
- Scanner: rule-based-scanner

```text
int tls_aad_len;            /* TLS AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:41 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 317. 整数运算可能溢出

- Finding ID: `a13ac0bcf273`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:50`
- Scanner: rule-based-scanner

```text
int key_set;                /* Set if key initialised */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 318. 整数运算可能溢出

- Finding ID: `d089f1f1ec2d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:51`
- Scanner: rule-based-scanner

```text
int iv_set;                 /* Set if an iv is set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:51 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 319. 整数运算可能溢出

- Finding ID: `3bced4b53896`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:52`
- Scanner: rule-based-scanner

```text
int tag_set;                /* Set if tag is valid */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:52 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 320. 整数运算可能溢出

- Finding ID: `b8e9c637c2ec`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:53`
- Scanner: rule-based-scanner

```text
int len_set;                /* Set if message length set */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 321. 整数运算可能溢出

- Finding ID: `797cacd85239`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_aria.c:55`
- Scanner: rule-based-scanner

```text
int tls_aad_len;            /* TLS AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_aria.c:55 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 322. 整数运算可能溢出

- Finding ID: `de61369ff590`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_rc2.c:36`
- Scanner: rule-based-scanner

```text
int key_bits;               /* effective key bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc2.c:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 323. 使用弱加密算法或不安全哈希

- Finding ID: `b49e49a37c38`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/evp/e_rc4.c:91`
- Scanner: rule-based-scanner

```text
RC4(&data(ctx)->ks, inl, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4.c:91 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 324. 整数运算可能溢出

- Finding ID: `bcfaf00c8bd8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_rc4_hmac_md5.c:81`
- Scanner: rule-based-scanner

```text
size_t rc4_off = 32 - 1 - (key->ks.x & (32 - 1)), /* 32 is $MOD from
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4_hmac_md5.c:81 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 325. 使用弱加密算法或不安全哈希

- Finding ID: `2ea3e971c3b3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/evp/e_rc4_hmac_md5.c:102`
- Scanner: rule-based-scanner

```text
RC4(&key->ks, rc4_off, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4_hmac_md5.c:102 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 326. 使用弱加密算法或不安全哈希

- Finding ID: `f1ef2d36f484`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/evp/e_rc4_hmac_md5.c:130`
- Scanner: rule-based-scanner

```text
RC4(&key->ks, len - rc4_off, out + rc4_off, out + rc4_off);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4_hmac_md5.c:130 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 327. 使用弱加密算法或不安全哈希

- Finding ID: `c1b7628d509a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/evp/e_rc4_hmac_md5.c:132`
- Scanner: rule-based-scanner

```text
RC4(&key->ks, len - rc4_off, in + rc4_off, out + rc4_off);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4_hmac_md5.c:132 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 328. 使用弱加密算法或不安全哈希

- Finding ID: `4392c0cc090b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/evp/e_rc4_hmac_md5.c:145`
- Scanner: rule-based-scanner

```text
RC4(&key->ks, rc4_off, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4_hmac_md5.c:145 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 329. 使用弱加密算法或不安全哈希

- Finding ID: `7cc26a709bec`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/evp/e_rc4_hmac_md5.c:164`
- Scanner: rule-based-scanner

```text
RC4(&key->ks, len - rc4_off, in + rc4_off, out + rc4_off);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc4_hmac_md5.c:164 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 330. 整数运算可能溢出

- Finding ID: `2eb070d9a3e8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/e_rc5.c:32`
- Scanner: rule-based-scanner

```text
int rounds;                 /* number of rounds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/e_rc5.c:32 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 331. 整数运算可能溢出

- Finding ID: `f28ade32bbfe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_fetch.c:47`
- Scanner: rule-based-scanner

```text
int operation_id;            /* For get_evp_method_from_store() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_fetch.c:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 332. 整数运算可能溢出

- Finding ID: `2bdd74bc4c9f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_fetch.c:48`
- Scanner: rule-based-scanner

```text
int name_id;                 /* For get_evp_method_from_store() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_fetch.c:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 333. 整数运算可能溢出

- Finding ID: `6ae6ff56db0e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_lib.c:83`
- Scanner: rule-based-scanner

```text
int ret = -1;                /* Assume the worst */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_lib.c:83 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 334. 整数运算可能溢出

- Finding ID: `4df76c0aa8df`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_lib.c:174`
- Scanner: rule-based-scanner

```text
int ret = -1;                /* Assume the worst */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_lib.c:174 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 335. 整数运算可能溢出

- Finding ID: `a8dc4c15612e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:40`
- Scanner: rule-based-scanner

```text
int encrypt;                /* encrypt or decrypt */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:40 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 336. 整数运算可能溢出

- Finding ID: `9f1e215dabb6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:41`
- Scanner: rule-based-scanner

```text
int buf_len;                /* number we have left */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:41 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 337. 整数运算可能溢出

- Finding ID: `8919e6b869c3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:45`
- Scanner: rule-based-scanner

```text
int num;                    /* used by cfb/ofb/ctr mode */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 338. 整数运算可能溢出

- Finding ID: `f4e89869a707`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:48`
- Scanner: rule-based-scanner

```text
int key_len;                /* May change for variable length cipher */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 339. 整数运算可能溢出

- Finding ID: `311669f094e4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:49`
- Scanner: rule-based-scanner

```text
int iv_len;                 /* IV length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:49 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 340. 整数运算可能溢出

- Finding ID: `5f5202c069a1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:50`
- Scanner: rule-based-scanner

```text
unsigned long flags;        /* Various flags */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:50 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 341. 整数运算可能溢出

- Finding ID: `e86055d3efaa`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_local.h:95`
- Scanner: rule-based-scanner

```text
int id;                      /* libcrypto internal */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_local.h:95 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 342. 整数运算可能溢出

- Finding ID: `93f1537fd345`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/evp_pbe.c:183`
- Scanner: rule-based-scanner

```text
int ret = (*a)->pbe_type - (*b)->pbe_type;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/evp_pbe.c:183 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 343. 整数运算可能溢出

- Finding ID: `60e4e52aafbe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/p_lib.c:1128`
- Scanner: rule-based-scanner

```text
long i = BIO_get_indent(*out);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/p_lib.c:1128 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 344. 整数运算可能溢出

- Finding ID: `e140ff108d69`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/evp/p_lib.c:1165`
- Scanner: rule-based-scanner

```text
int ret = -2;                /* default to unsupported */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/evp/p_lib.c:1165 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 345. 整数运算可能溢出

- Finding ID: `82d259461647`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ffc/ffc_params_generate.c:319`
- Scanner: rule-based-scanner

```text
int m = *retm;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ffc/ffc_params_generate.c:319 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 346. 整数运算可能溢出

- Finding ID: `8e1d462a192b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:44`
- Scanner: rule-based-scanner

```text
int state;                  /* Current I/O state */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:44 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 347. 整数运算可能溢出

- Finding ID: `54281d31b39c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:46`
- Scanner: rule-based-scanner

```text
int buf_size;               /* Buffer size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:46 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 348. 整数运算可能溢出

- Finding ID: `5738dce23230`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:47`
- Scanner: rule-based-scanner

```text
int free_wbio;              /* wbio allocated internally, free with ctx */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:47 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 349. 整数运算可能溢出

- Finding ID: `49ab8bf0b1b5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:52`
- Scanner: rule-based-scanner

```text
int use_ssl;                /* Use HTTPS */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:52 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 350. 整数运算可能溢出

- Finding ID: `51ae32a391ef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:58`
- Scanner: rule-based-scanner

```text
int method_POST;            /* HTTP method is POST (else GET) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:58 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 351. 整数运算可能溢出

- Finding ID: `6269912e743d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:60`
- Scanner: rule-based-scanner

```text
int expect_asn1;            /* Response must be ASN.1-encoded */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:60 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 352. 整数运算可能溢出

- Finding ID: `7151c0e4ffdb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:62`
- Scanner: rule-based-scanner

```text
long len_to_send;           /* Number of bytes still to send */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 353. 整数运算可能溢出

- Finding ID: `811b1ed085af`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:63`
- Scanner: rule-based-scanner

```text
size_t resp_len;            /* Length of response */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:63 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 354. 整数运算可能溢出

- Finding ID: `ac1be208ffb2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:64`
- Scanner: rule-based-scanner

```text
size_t max_resp_len;        /* Maximum length of response, or 0 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 355. 整数运算可能溢出

- Finding ID: `fab5a7b18ee2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:65`
- Scanner: rule-based-scanner

```text
int keep_alive;             /* Persistent conn. 0=no, 1=prefer, 2=require */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 356. 整数运算可能溢出

- Finding ID: `ace028ff2800`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/http/http_client.c:347`
- Scanner: rule-based-scanner

```text
int add_host = host != NULL && *host != '\0';
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/http/http_client.c:347 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 357. 整数运算可能溢出

- Finding ID: `9bd4ddb35725`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/idea/i_cfb64.c:31`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/idea/i_cfb64.c:31 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 358. 整数运算可能溢出

- Finding ID: `fcaf0effc0de`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/idea/i_ofb64.c:30`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/idea/i_ofb64.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 359. 整数运算可能溢出

- Finding ID: `3fa6fe27bc9d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/lhash/lhash_local.h:27`
- Scanner: rule-based-scanner

```text
unsigned long up_load;      /* load times 256 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/lhash/lhash_local.h:27 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 360. 整数运算可能溢出

- Finding ID: `03867f57b4e2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/lhash/lhash_local.h:28`
- Scanner: rule-based-scanner

```text
unsigned long down_load;    /* load times 256 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/lhash/lhash_local.h:28 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 361. 使用弱加密算法或不安全哈希

- Finding ID: `6fe17de5d13e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/md5/md5_one.c:25`
- Scanner: rule-based-scanner

```text
unsigned char *MD5(const unsigned char *d, size_t n, unsigned char *md)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/md5/md5_one.c:25 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 362. 整数运算可能溢出

- Finding ID: `04033591328f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/mem_sec.c:312`
- Scanner: rule-based-scanner

```text
size_t bittable_size; /* size in bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/mem_sec.c:312 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 363. 整数运算可能溢出

- Finding ID: `d7dbe1a0cecd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/modes/ccm128.c:43`
- Scanner: rule-based-scanner

```text
unsigned int L = ctx->nonce.c[0] & 7; /* the L parameter */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/modes/ccm128.c:43 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 364. 整数运算可能溢出

- Finding ID: `0fb5f0b0632e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/modes/ccm128.c:434`
- Scanner: rule-based-scanner

```text
unsigned int M = (ctx->nonce.c[0] >> 3) & 7; /* the M parameter */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/modes/ccm128.c:434 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 365. 整数运算可能溢出

- Finding ID: `1b609a806fbc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/modes/wrap128.c:194`
- Scanner: rule-based-scanner

```text
const size_t blocks_padded = (inlen + 7) / 8; /* CEILING(m/8) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/modes/wrap128.c:194 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 366. 整数运算可能溢出

- Finding ID: `863175fb5546`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/modes/wrap128.c:195`
- Scanner: rule-based-scanner

```text
const size_t padded_len = blocks_padded * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/modes/wrap128.c:195 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 367. 整数运算可能溢出

- Finding ID: `7fc95d365d19`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/o_str.c:230`
- Scanner: rule-based-scanner

```text
size_t len = has_sep ? buflen * 3 : 1 + buflen * 2;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/o_str.c:230 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 368. 整数运算可能溢出

- Finding ID: `b7c40aac4104`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/o_time.c:189`
- Scanner: rule-based-scanner

```text
long n = (4 * L) / 146097;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/o_time.c:189 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 369. 整数运算可能溢出

- Finding ID: `41a532631664`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/param_build.c:359`
- Scanner: rule-based-scanner

```text
const size_t p_blks = ossl_param_bytes_to_blocks((1 + num) * sizeof(*params));
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/param_build.c:359 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 370. 整数运算可能溢出

- Finding ID: `9f486956ea36`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/param_build.c:361`
- Scanner: rule-based-scanner

```text
const size_t ss = OSSL_PARAM_ALIGN_SIZE * bld->secure_blocks;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/param_build.c:361 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 371. 整数运算可能溢出

- Finding ID: `637702f81a91`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/params_dup.c:25`
- Scanner: rule-based-scanner

```text
size_t blocks;    /* Number of aligned blocks */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/params_dup.c:25 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 372. 整数运算可能溢出

- Finding ID: `7b293c0de3fd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/params_dup.c:26`
- Scanner: rule-based-scanner

```text
size_t alloc_sz;  /* The size of the allocated buffer (in bytes) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/params_dup.c:26 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 373. 整数运算可能溢出

- Finding ID: `102d2e54df11`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/params_dup.c:106`
- Scanner: rule-based-scanner

```text
int param_count = 1; /* Include terminator in the count */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/params_dup.c:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 374. 整数运算可能溢出

- Finding ID: `3ee429e1f6ba`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/pem/pem_lib.c:419`
- Scanner: rule-based-scanner

```text
long len = *plen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/pem/pem_lib.c:419 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 375. 整数运算可能溢出

- Finding ID: `7dfa92c7d5cc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/pem/pem_lib.c:420`
- Scanner: rule-based-scanner

```text
int ilen = (int) len;       /* EVP_DecryptUpdate etc. take int lengths */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/pem/pem_lib.c:420 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 376. 整数运算可能溢出

- Finding ID: `96719e4531d1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/pem/pvkfmt.c:958`
- Scanner: rule-based-scanner

```text
int ispub = 0;               /* PVK keys are always private */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/pem/pvkfmt.c:958 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 377. 整数运算可能溢出

- Finding ID: `98bd03f44171`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/pem/pvkfmt.c:973`
- Scanner: rule-based-scanner

```text
int ispub = 0;               /* PVK keys are always private */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/pem/pvkfmt.c:973 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 378. 整数运算可能溢出

- Finding ID: `704bcbd7bc14`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/provider_core.c:166`
- Scanner: rule-based-scanner

```text
int error_lib;     /* ERR library number, one for each provider */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/provider_core.c:166 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 379. 整数运算可能溢出

- Finding ID: `70b86955e194`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/punycode.c:125`
- Scanner: rule-based-scanner

```text
unsigned int max_out = *pout_length;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/punycode.c:125 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 380. 整数运算可能溢出

- Finding ID: `a477aa5386c6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rc2/rc2cfb64.c:30`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rc2/rc2cfb64.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 381. 整数运算可能溢出

- Finding ID: `9fe40820c4f9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rc2/rc2ofb64.c:29`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rc2/rc2ofb64.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 382. 使用弱加密算法或不安全哈希

- Finding ID: `a875cb11b815`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/rc4/rc4_enc.c:27`
- Scanner: rule-based-scanner

```text
void RC4(RC4_KEY *key, size_t len, const unsigned char *indata,
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rc4/rc4_enc.c:27 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 383. 整数运算可能溢出

- Finding ID: `361ef155e6d7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rc5/rc5cfb64.c:30`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rc5/rc5cfb64.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 384. 整数运算可能溢出

- Finding ID: `2c49d5e38488`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rc5/rc5ofb64.c:29`
- Scanner: rule-based-scanner

```text
register int n = *num;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rc5/rc5ofb64.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 385. 使用弱加密算法或不安全哈希

- Finding ID: `bc66710a6722`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/rsa/rsa_ameth.c:236`
- Scanner: rule-based-scanner

```text
} else if (BIO_puts(bp, "sha1 (default)") <= 0) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_ameth.c:236 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 386. 使用弱加密算法或不安全哈希

- Finding ID: `8714b6d7ac50`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/rsa/rsa_ameth.c:260`
- Scanner: rule-based-scanner

```text
} else if (BIO_puts(bp, "mgf1 with sha1 (default)") <= 0) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_ameth.c:260 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 387. 整数运算可能溢出

- Finding ID: `4048e5147bdd`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rsa/rsa_lib.c:223`
- Scanner: rule-based-scanner

```text
static const unsigned int cbrt_scale = 1 << (2 * 18 / 3);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_lib.c:223 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 388. 整数运算可能溢出

- Finding ID: `bee49c077db6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rsa/rsa_lib.c:226`
- Scanner: rule-based-scanner

```text
static const unsigned int log_2  = 0x02c5c8;    /* scale * log(2) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_lib.c:226 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 389. 整数运算可能溢出

- Finding ID: `6a06ebca2ea5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rsa/rsa_lib.c:227`
- Scanner: rule-based-scanner

```text
static const unsigned int log_e  = 0x05c551;    /* scale * log2(M_E) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_lib.c:227 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 390. 整数运算可能溢出

- Finding ID: `7a405a1d7213`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rsa/rsa_lib.c:228`
- Scanner: rule-based-scanner

```text
static const unsigned int c1_923 = 0x07b126;    /* scale * 1.923 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_lib.c:228 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 391. 整数运算可能溢出

- Finding ID: `2fc61c869416`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/rsa/rsa_lib.c:229`
- Scanner: rule-based-scanner

```text
static const unsigned int c4_690 = 0x12c28f;    /* scale * 4.690 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/rsa/rsa_lib.c:229 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 392. 使用弱加密算法或不安全哈希

- Finding ID: `32610f3aaaed`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `crypto/sha/sha1_one.c:38`
- Scanner: rule-based-scanner

```text
unsigned char *SHA1(const unsigned char *d, size_t n, unsigned char *md)
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/sha/sha1_one.c:38 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 393. 整数运算可能溢出

- Finding ID: `adb5bd3478cc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/stack/stack.c:159`
- Scanner: rule-based-scanner

```text
const int limit = (max_nodes / 3) * 2 + (max_nodes % 3 ? 1 : 0);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/stack/stack.c:159 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 394. 整数运算可能溢出

- Finding ID: `db55ad95aa52`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/store/store_meth.c:93`
- Scanner: rule-based-scanner

```text
int scheme_id;               /* For get_loader_from_store() */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/store/store_meth.c:93 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 395. 整数运算可能溢出

- Finding ID: `7b01daf92343`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ts/ts_local.h:113`
- Scanner: rule-based-scanner

```text
unsigned clock_precision_digits; /* fraction of seconds in time stamp
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ts/ts_local.h:113 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 396. 整数运算可能溢出

- Finding ID: `8f2add259eb8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ts/ts_local.h:115`
- Scanner: rule-based-scanner

```text
unsigned flags;             /* Optional info, see values above. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ts/ts_local.h:115 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 397. 整数运算可能溢出

- Finding ID: `7ff69331adee`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ui/ui_local.h:64`
- Scanner: rule-based-scanner

```text
int input_flags;            /* Flags from the user */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ui/ui_local.h:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 398. 整数运算可能溢出

- Finding ID: `03855b7be912`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ui/ui_local.h:77`
- Scanner: rule-based-scanner

```text
int result_minsize; /* Input: minimum required size of the
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ui/ui_local.h:77 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 399. 整数运算可能溢出

- Finding ID: `eef3ac8bfefb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ui/ui_local.h:79`
- Scanner: rule-based-scanner

```text
int result_maxsize; /* Input: maximum permitted size of the
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ui/ui_local.h:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 400. 整数运算可能溢出

- Finding ID: `e280a66c6ba1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/ui/ui_local.h:91`
- Scanner: rule-based-scanner

```text
int flags;                  /* flags for internal use */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/ui/ui_local.h:91 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 401. 整数运算可能溢出

- Finding ID: `3b3c89382ec2`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/whrlpool/wp_dgst.c:78`
- Scanner: rule-based-scanner

```text
size_t chunk = ((size_t)1) << (sizeof(size_t) * 8 - 4);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/whrlpool/wp_dgst.c:78 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 402. 整数运算可能溢出

- Finding ID: `fba9b865f505`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/pcy_tree.c:92`
- Scanner: rule-based-scanner

```text
int n = sk_X509_num(certs) - 1; /* RFC5280 paths omit the TA */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/pcy_tree.c:92 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 403. 整数运算可能溢出

- Finding ID: `171109195882`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/v3_utl.c:45`
- Scanner: rule-based-scanner

```text
int sk_allocated = (*extlist == NULL);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/v3_utl.c:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 404. 整数运算可能溢出

- Finding ID: `e25d10d30133`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/v3_utl.c:585`
- Scanner: rule-based-scanner

```text
size_t pattern_len = *plen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/v3_utl.c:585 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 405. 整数运算可能溢出

- Finding ID: `6ca47931b2bf`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_cmp.c:241`
- Scanner: rule-based-scanner

```text
int n = sk_X509_num(certs /* may be NULL */);
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_cmp.c:241 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 406. 整数运算可能溢出

- Finding ID: `3341ee5d0435`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:25`
- Scanner: rule-based-scanner

```text
unsigned long flags;        /* Various verify flags */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:25 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 407. 整数运算可能溢出

- Finding ID: `0654526ffdef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:26`
- Scanner: rule-based-scanner

```text
int purpose;                /* purpose to check untrusted certificates */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:26 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 408. 整数运算可能溢出

- Finding ID: `c0fb58d55542`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:27`
- Scanner: rule-based-scanner

```text
int trust;                  /* trust setting to check */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:27 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 409. 整数运算可能溢出

- Finding ID: `21fa9eb6adbe`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:28`
- Scanner: rule-based-scanner

```text
int depth;                  /* Verify depth */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:28 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 410. 整数运算可能溢出

- Finding ID: `5785bdd2a5d5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:29`
- Scanner: rule-based-scanner

```text
int auth_level;             /* Security level for chain verification */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 411. 整数运算可能溢出

- Finding ID: `938e467a4d45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:33`
- Scanner: rule-based-scanner

```text
unsigned int hostflags;     /* Flags to control matching features */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:33 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 412. 整数运算可能溢出

- Finding ID: `2b4be3f03719`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:38`
- Scanner: rule-based-scanner

```text
size_t iplen;               /* Length of IP address */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 413. 整数运算可能溢出

- Finding ID: `11224e1c198a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:102`
- Scanner: rule-based-scanner

```text
int init;                   /* have we been started */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:102 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 414. 整数运算可能溢出

- Finding ID: `8c410320ce00`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:103`
- Scanner: rule-based-scanner

```text
int skip;                   /* don't use us. */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:103 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 415. 整数运算可能溢出

- Finding ID: `2131b9881d1a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_local.h:116`
- Scanner: rule-based-scanner

```text
int cache;                  /* if true, stash any hits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_local.h:116 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 416. 整数运算可能溢出

- Finding ID: `fb53bc95d474`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `crypto/x509/x509_vfy.c:1205`
- Scanner: rule-based-scanner

```text
unsigned int tmp_reasons = *preasons, crl_reasons;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | crypto/x509/x509_vfy.c:1205 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 417. 整数运算可能溢出

- Finding ID: `b0f1b8cd2b34`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_devcrypto.c:107`
- Scanner: rule-based-scanner

```text
int op;                      /* COP_ENCRYPT or COP_DECRYPT */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_devcrypto.c:107 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 418. 整数运算可能溢出

- Finding ID: `2076b63ceb74`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_devcrypto.c:108`
- Scanner: rule-based-scanner

```text
unsigned long mode;          /* EVP_CIPH_*_MODE */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_devcrypto.c:108 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 419. 整数运算可能溢出

- Finding ID: `b6d7865e5f99`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_loader_attic.c:1572`
- Scanner: rule-based-scanner

```text
long len = 0;               /* DER encoded data length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_loader_attic.c:1572 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 420. 整数运算可能溢出

- Finding ID: `bddd1df50dfb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_ossltest.c:277`
- Scanner: rule-based-scanner

```text
size_t payload_length;      /* AAD length in decrypt case */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_ossltest.c:277 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 421. 整数运算可能溢出

- Finding ID: `506cc0baccc5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_padlock.c:88`
- Scanner: rule-based-scanner

```text
static int padlock_use_ace = 0; /* Advanced Cryptography Engine */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_padlock.c:88 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 422. 整数运算可能溢出

- Finding ID: `91e232fdb458`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_padlock.c:89`
- Scanner: rule-based-scanner

```text
static int padlock_use_rng = 0; /* Random Number Generator */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_padlock.c:89 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 423. 整数运算可能溢出

- Finding ID: `392a72938d9b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `engines/e_padlock.c:608`
- Scanner: rule-based-scanner

```text
int key_len = EVP_CIPHER_CTX_get_key_length(ctx) * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | engines/e_padlock.c:608 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 424. 整数运算可能溢出

- Finding ID: `09fd54ae3d62`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/asn1.h:119`
- Scanner: rule-based-scanner

```text
int flags;                  /* Should we free this one */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/asn1.h:119 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 425. 整数运算可能溢出

- Finding ID: `46a79826ae7d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/evp.h:94`
- Scanner: rule-based-scanner

```text
size_t dist_id_len; /* The length of the distinguishing ID */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/evp.h:94 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 426. 整数运算可能溢出

- Finding ID: `d5fe824b8c45`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/evp.h:262`
- Scanner: rule-based-scanner

```text
int ctx_size;               /* how big does the ctx->md_data need to be */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/evp.h:262 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 427. 整数运算可能溢出

- Finding ID: `f09ce80dd5da`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:73`
- Scanner: rule-based-scanner

```text
size_t len; /* current number of random bytes contained in the pool */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:73 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 428. 整数运算可能溢出

- Finding ID: `7bf3584a6ce7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:75`
- Scanner: rule-based-scanner

```text
int attached;  /* true pool was attached to existing buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 429. 整数运算可能溢出

- Finding ID: `fcfcb0878ba9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:76`
- Scanner: rule-based-scanner

```text
int secure;    /* 1: allocated on the secure heap, 0: otherwise */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 430. 整数运算可能溢出

- Finding ID: `bc16f45c5195`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:78`
- Scanner: rule-based-scanner

```text
size_t min_len; /* minimum number of random bytes requested */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:78 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 431. 整数运算可能溢出

- Finding ID: `de39a9285e7c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:79`
- Scanner: rule-based-scanner

```text
size_t max_len; /* maximum number of random bytes (allocated buffer size) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:79 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 432. 整数运算可能溢出

- Finding ID: `7ad09b1a46ff`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:80`
- Scanner: rule-based-scanner

```text
size_t alloc_len; /* current number of bytes allocated */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:80 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 433. 整数运算可能溢出

- Finding ID: `21e88407c5c4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:81`
- Scanner: rule-based-scanner

```text
size_t entropy; /* current entropy count in bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:81 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 434. 整数运算可能溢出

- Finding ID: `7a65849251a6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rand_pool.h:82`
- Scanner: rule-based-scanner

```text
size_t entropy_requested; /* requested entropy count in bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rand_pool.h:82 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 435. 整数运算可能溢出

- Finding ID: `59677b33e784`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/rsa.h:23`
- Scanner: rule-based-scanner

```text
int algorithm_nid;       /* Currently always NID_mgf1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/rsa.h:23 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 436. 整数运算可能溢出

- Finding ID: `327843b846e4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/x509.h:34`
- Scanner: rule-based-scanner

```text
int set;                    /* index of RDNSequence for this entry */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/x509.h:34 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 437. 整数运算可能溢出

- Finding ID: `fa9df8436cca`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/x509.h:35`
- Scanner: rule-based-scanner

```text
int size;                   /* temp variable */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/x509.h:35 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 438. 整数运算可能溢出

- Finding ID: `a5263b8c1aa5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/crypto/x509.h:41`
- Scanner: rule-based-scanner

```text
int modified;               /* true if 'bytes' needs to be built */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/crypto/x509.h:41 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 439. 整数运算可能溢出

- Finding ID: `3f3f96430fd5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/cryptlib.h:121`
- Scanner: rule-based-scanner

```text
long argl;                  /* Arbitrary long */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/cryptlib.h:121 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 440. 整数运算可能溢出

- Finding ID: `f38953ae91f0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/cryptlib.h:123`
- Scanner: rule-based-scanner

```text
int priority;               /* Priority ordering for freeing */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/cryptlib.h:123 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 441. 整数运算可能溢出

- Finding ID: `d68a76d032c6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/dane.h:61`
- Scanner: rule-based-scanner

```text
unsigned long   flags;      /* feature bitmask */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/dane.h:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 442. 整数运算可能溢出

- Finding ID: `d29fc09847b1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/dane.h:74`
- Scanner: rule-based-scanner

```text
int             mdpth;      /* Depth of matched cert */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/dane.h:74 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 443. 整数运算可能溢出

- Finding ID: `b0dde89e43b4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/dane.h:75`
- Scanner: rule-based-scanner

```text
int             pdpth;      /* Depth of PKIX trust */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/dane.h:75 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 444. 整数运算可能溢出

- Finding ID: `0328026e5a91`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/dane.h:76`
- Scanner: rule-based-scanner

```text
unsigned long   flags;      /* feature bitmask */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/dane.h:76 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 445. 整数运算可能溢出

- Finding ID: `1db1830938f1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/ffc.h:99`
- Scanner: rule-based-scanner

```text
int nid; /* The identity of a named group */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/ffc.h:99 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 446. 整数运算可能溢出

- Finding ID: `47502f8bfdc4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/ffc.h:106`
- Scanner: rule-based-scanner

```text
int h; /* loop counter for unverifiable g */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/ffc.h:106 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 447. 整数运算可能溢出

- Finding ID: `91f7440a41c9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/sha3.h:36`
- Scanner: rule-based-scanner

```text
size_t block_size;          /* cached ctx->digest->block_size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sha3.h:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 448. 整数运算可能溢出

- Finding ID: `6c7c8852cfb4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/sha3.h:37`
- Scanner: rule-based-scanner

```text
size_t md_size;             /* output length, variable in XOF */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sha3.h:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 449. 整数运算可能溢出

- Finding ID: `52a61d32f2e6`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/internal/sha3.h:38`
- Scanner: rule-based-scanner

```text
size_t bufsz;               /* used bytes in below buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/internal/sha3.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 450. 整数运算可能溢出

- Finding ID: `b0eb2d767fe7`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/buffer.h:43`
- Scanner: rule-based-scanner

```text
size_t length;              /* current number of bytes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/buffer.h:43 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 451. 整数运算可能溢出

- Finding ID: `1bd75ca094f3`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/buffer.h:45`
- Scanner: rule-based-scanner

```text
size_t max;                 /* size of buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/buffer.h:45 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 452. 整数运算可能溢出

- Finding ID: `9441888a8852`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/cast.h:38`
- Scanner: rule-based-scanner

```text
int short_key;              /* Use reduced rounds for short key */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/cast.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 453. 整数运算可能溢出

- Finding ID: `f6c9b997138a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/core.h:84`
- Scanner: rule-based-scanner

```text
unsigned int data_type;      /* declare what kind of content is in buffer */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/core.h:84 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 454. 整数运算可能溢出

- Finding ID: `6fa0db740071`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/core.h:86`
- Scanner: rule-based-scanner

```text
size_t data_size;            /* data size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/core.h:86 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 455. 整数运算可能溢出

- Finding ID: `756651295633`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/core.h:87`
- Scanner: rule-based-scanner

```text
size_t return_size;          /* returned content size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/core.h:87 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 456. 整数运算可能溢出

- Finding ID: `7c8c80b7475d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/engine.h:258`
- Scanner: rule-based-scanner

```text
unsigned int cmd_num;       /* The command number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/engine.h:258 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 457. 整数运算可能溢出

- Finding ID: `eb6080814671`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/engine.h:261`
- Scanner: rule-based-scanner

```text
unsigned int cmd_flags;     /* The input the command expects */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/engine.h:261 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 458. 使用弱加密算法或不安全哈希

- Finding ID: `21c45852c350`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `include/openssl/md5.h:52`
- Scanner: rule-based-scanner

```text
OSSL_DEPRECATEDIN_3_0 unsigned char *MD5(const unsigned char *d, size_t n,
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/md5.h:52 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 459. 整数运算可能溢出

- Finding ID: `913c94dca524`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `include/openssl/mdc2.h:38`
- Scanner: rule-based-scanner

```text
unsigned int pad_type;   /* either 1 or 2, default 1 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/mdc2.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 460. 使用弱加密算法或不安全哈希

- Finding ID: `4a75df0ff02a`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `include/openssl/rc4.h:37`
- Scanner: rule-based-scanner

```text
OSSL_DEPRECATEDIN_3_0 void RC4(RC4_KEY *key, size_t len,
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/rc4.h:37 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 461. 使用弱加密算法或不安全哈希

- Finding ID: `88ad672b1728`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `include/openssl/sha.h:55`
- Scanner: rule-based-scanner

```text
unsigned char *SHA1(const unsigned char *d, size_t n, unsigned char *md);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | include/openssl/sha.h:55 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 462. 整数运算可能溢出

- Finding ID: `6150faa1b1fb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/common/capabilities.c:25`
- Scanner: rule-based-scanner

```text
unsigned int group_id;   /* Group ID */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/common/capabilities.c:25 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 463. 整数运算可能溢出

- Finding ID: `e51e3c47e7d4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/common/capabilities.c:26`
- Scanner: rule-based-scanner

```text
unsigned int secbits;    /* Bits of security */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/common/capabilities.c:26 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 464. 整数运算可能溢出

- Finding ID: `e983f0db3a2e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/common/capabilities.c:27`
- Scanner: rule-based-scanner

```text
int mintls;              /* Minimum TLS version, -1 unsupported */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/common/capabilities.c:27 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 465. 整数运算可能溢出

- Finding ID: `5d4084a54410`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/common/capabilities.c:28`
- Scanner: rule-based-scanner

```text
int maxtls;              /* Maximum TLS version (or 0 for undefined) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/common/capabilities.c:28 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 466. 整数运算可能溢出

- Finding ID: `b6efd1565ee1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/common/capabilities.c:29`
- Scanner: rule-based-scanner

```text
int mindtls;             /* Minimum DTLS version, -1 unsupported */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/common/capabilities.c:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 467. 整数运算可能溢出

- Finding ID: `9647c88ce592`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/common/capabilities.c:30`
- Scanner: rule-based-scanner

```text
int maxdtls;             /* Maximum DTLS version (or 0 for undefined) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/common/capabilities.c:30 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 468. 整数运算可能溢出

- Finding ID: `03b70f4b55d4`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/fips/self_test_kats.c:258`
- Scanner: rule-based-scanner

```text
int prediction_resistance = 1; /* Causes a reseed */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/fips/self_test_kats.c:258 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 469. 整数运算可能溢出

- Finding ID: `895a277d0543`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha.h:39`
- Scanner: rule-based-scanner

```text
size_t payload_length;      /* AAD length in decrypt case */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_cbc_hmac_sha.h:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 470. 整数运算可能溢出

- Finding ID: `bef26bd41d49`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c:138`
- Scanner: rule-based-scanner

```text
unsigned int x4 = 4 * n4x, minblocks, processed = 0;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c:138 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 471. 整数运算可能溢出

- Finding ID: `6053ce824611`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c:380`
- Scanner: rule-based-scanner

```text
size_t iv = 0; /* explicit IV in TLS 1.1 and later */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c:380 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 472. 整数运算可能溢出

- Finding ID: `8fb2313e768e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c:142`
- Scanner: rule-based-scanner

```text
unsigned int x4 = 4 * n4x, minblocks, processed = 0;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c:142 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 473. 整数运算可能溢出

- Finding ID: `baa182a5e606`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c:403`
- Scanner: rule-based-scanner

```text
size_t iv = 0; /* explicit IV in TLS 1.1 and * later */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c:403 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 474. 整数运算可能溢出

- Finding ID: `b9f182415135`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_ccm.h:42`
- Scanner: rule-based-scanner

```text
unsigned int fc;   /* fc has same offset as ks.ks.rounds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_ccm.h:42 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 475. 整数运算可能溢出

- Finding ID: `febd6d42274d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_gcm.h:32`
- Scanner: rule-based-scanner

```text
unsigned int hsflag;    /* hash subkey set flag */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_gcm.h:32 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 476. 整数运算可能溢出

- Finding ID: `0be30acc11c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_ocb.h:29`
- Scanner: rule-based-scanner

```text
unsigned int iv_state;      /* set to one of IV_STATE_XXX */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_ocb.h:29 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 477. 整数运算可能溢出

- Finding ID: `5d1c3fa2e9c8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_siv.h:25`
- Scanner: rule-based-scanner

```text
unsigned int mode;       /* The mode that we are using */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_siv.h:25 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 478. 整数运算可能溢出

- Finding ID: `5924bae1a268`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_siv.h:27`
- Scanner: rule-based-scanner

```text
size_t keylen;           /* The input keylength (twice the alg key length) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_siv.h:27 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 479. 整数运算可能溢出

- Finding ID: `9a42d7063bb9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_siv.h:28`
- Scanner: rule-based-scanner

```text
size_t taglen;           /* the taglen is the same as the sivlen */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_siv.h:28 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 480. 整数运算可能溢出

- Finding ID: `a1fddc21c65f`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_aes_xts_hw.c:22`
- Scanner: rule-based-scanner

```text
size_t bits = bytes * 8;                                                   \
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_aes_xts_hw.c:22 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 481. 使用弱加密算法或不安全哈希

- Finding ID: `6f4012cdaa70`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:78`
- Scanner: rule-based-scanner

```text
RC4(ks, rc4_off, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:78 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 482. 使用弱加密算法或不安全哈希

- Finding ID: `f38a844858ed`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:106`
- Scanner: rule-based-scanner

```text
RC4(ks, len - rc4_off, out + rc4_off, out + rc4_off);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:106 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 483. 使用弱加密算法或不安全哈希

- Finding ID: `7bda85b602cc`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:108`
- Scanner: rule-based-scanner

```text
RC4(ks, len - rc4_off, in + rc4_off, out + rc4_off);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:108 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 484. 使用弱加密算法或不安全哈希

- Finding ID: `a6251166f041`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:123`
- Scanner: rule-based-scanner

```text
RC4(ks, rc4_off, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:123 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 485. 使用弱加密算法或不安全哈希

- Finding ID: `04bacc08243b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:142`
- Scanner: rule-based-scanner

```text
RC4(ks, len - rc4_off, in + rc4_off, out + rc4_off);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c:142 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 486. 使用弱加密算法或不安全哈希

- Finding ID: `199a7af049a3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `providers/implementations/ciphers/cipher_rc4_hw.c:32`
- Scanner: rule-based-scanner

```text
RC4(&rctx->ks.ks, len, in, out);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc4_hw.c:32 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 487. 整数运算可能溢出

- Finding ID: `382a3a42b06d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/cipher_rc5.h:19`
- Scanner: rule-based-scanner

```text
unsigned int rounds;       /* number of rounds */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/cipher_rc5.h:19 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 488. 整数运算可能溢出

- Finding ID: `7ac85da8b7c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/ciphercommon_block.c:61`
- Scanner: rule-based-scanner

```text
size_t bufremain = blocksize - *buflen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/ciphercommon_block.c:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 489. 整数运算可能溢出

- Finding ID: `1f7dec69d0d9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/ciphers/ciphercommon_block.c:111`
- Scanner: rule-based-scanner

```text
size_t len = *buflen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/ciphers/ciphercommon_block.c:111 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 490. 整数运算可能溢出

- Finding ID: `99cec746fe71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/encode_decode/decode_msblob2key.c:39`
- Scanner: rule-based-scanner

```text
int type;                 /* EVP key type */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/encode_decode/decode_msblob2key.c:39 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 491. 整数运算可能溢出

- Finding ID: `004ec8f55872`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/encode_decode/decode_pvk2key.c:40`
- Scanner: rule-based-scanner

```text
int type;                 /* EVP key type */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/encode_decode/decode_pvk2key.c:40 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 492. 整数运算可能溢出

- Finding ID: `cf0bb8f40504`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon.h:53`
- Scanner: rule-based-scanner

```text
size_t keylen;           /* key size (in bytes) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon.h:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 493. 整数运算可能溢出

- Finding ID: `391608b45039`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon.h:56`
- Scanner: rule-based-scanner

```text
size_t bufsz;            /* Number of bytes in buf */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon.h:56 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 494. 整数运算可能溢出

- Finding ID: `d4b827750efc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon.h:57`
- Scanner: rule-based-scanner

```text
unsigned int cts_mode;   /* Use to set the type for CTS modes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon.h:57 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 495. 整数运算可能溢出

- Finding ID: `ca950d3eb51e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon.h:66`
- Scanner: rule-based-scanner

```text
unsigned int tlsversion; /* If TLS padding is in use the TLS version number */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon.h:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 496. 整数运算可能溢出

- Finding ID: `4150f4a66d2b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon.h:72`
- Scanner: rule-based-scanner

```text
size_t tlsmacsize;       /* Size of the TLS MAC */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon.h:72 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 497. 整数运算可能溢出

- Finding ID: `2ecec6f1f9a1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon.h:73`
- Scanner: rule-based-scanner

```text
int removetlspad;        /* Whether TLS padding should be removed or not */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon.h:73 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 498. 整数运算可能溢出

- Finding ID: `14e4aa5e5b24`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_ccm.h:38`
- Scanner: rule-based-scanner

```text
size_t tls_aad_len;        /* TLS AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_ccm.h:38 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 499. 整数运算可能溢出

- Finding ID: `37ba29be8afc`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_gcm.h:36`
- Scanner: rule-based-scanner

```text
unsigned long long taadl; /* total AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_gcm.h:36 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 500. 整数运算可能溢出

- Finding ID: `2f17f2ef9e3e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_gcm.h:37`
- Scanner: rule-based-scanner

```text
unsigned long long tpcl; /* total plaintxt/ciphertxt len */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_gcm.h:37 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 501. 整数运算可能溢出

- Finding ID: `6a99008b2eed`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_gcm.h:48`
- Scanner: rule-based-scanner

```text
unsigned int mode;          /* The mode that we are using */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_gcm.h:48 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 502. 整数运算可能溢出

- Finding ID: `a285983a400c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_gcm.h:53`
- Scanner: rule-based-scanner

```text
size_t tls_aad_len;         /* TLS AAD length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_gcm.h:53 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 503. 整数运算可能溢出

- Finding ID: `01ee73e1870c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_gcm.h:61`
- Scanner: rule-based-scanner

```text
size_t bufsz;               /* Number of bytes in buf */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_gcm.h:61 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 504. 整数运算可能溢出

- Finding ID: `f7c609bd9658`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/include/prov/ciphercommon_gcm.h:64`
- Scanner: rule-based-scanner

```text
unsigned int iv_state;      /* set to one of IV_STATE_XXX */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/include/prov/ciphercommon_gcm.h:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 505. 整数运算可能溢出

- Finding ID: `1abbeb96165c`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/kdfs/sskdf.c:64`
- Scanner: rule-based-scanner

```text
size_t out_len; /* optional KMAC parameter */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/kdfs/sskdf.c:64 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 506. 整数运算可能溢出

- Finding ID: `222a656f29c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/kdfs/x942kdf.c:62`
- Scanner: rule-based-scanner

```text
size_t keklen; /* size in bytes */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/kdfs/x942kdf.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 507. 整数运算可能溢出

- Finding ID: `a25ed65e0a27`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/keymgmt/dh_kmgmt.c:65`
- Scanner: rule-based-scanner

```text
int gindex; /* optional  FIPS186-4 generator index (ignored if -1) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/keymgmt/dh_kmgmt.c:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 508. 整数运算可能溢出

- Finding ID: `c4edaee56ad9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/keymgmt/dh_kmgmt.c:66`
- Scanner: rule-based-scanner

```text
int gen_type; /* see dhtype2id */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/keymgmt/dh_kmgmt.c:66 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 509. 整数运算可能溢出

- Finding ID: `b6ac32800432`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/keymgmt/dh_kmgmt.c:67`
- Scanner: rule-based-scanner

```text
int generator; /* Used by DH_PARAMGEN_TYPE_GENERATOR in non fips mode only */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/keymgmt/dh_kmgmt.c:67 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 510. 整数运算可能溢出

- Finding ID: `4f65f434daea`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/keymgmt/dsa_kmgmt.c:62`
- Scanner: rule-based-scanner

```text
int gindex; /* optional  FIPS186-4 generator index (ignored if -1) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/keymgmt/dsa_kmgmt.c:62 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 511. 整数运算可能溢出

- Finding ID: `28c350bc6565`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/keymgmt/dsa_kmgmt.c:63`
- Scanner: rule-based-scanner

```text
int gen_type; /* DSA_PARAMGEN_TYPE_FIPS_186_2 or DSA_PARAMGEN_TYPE_FIPS_186_4 */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/keymgmt/dsa_kmgmt.c:63 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 512. 整数运算可能溢出

- Finding ID: `07fee1d73187`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `providers/implementations/rands/drbg_hash.c:80`
- Scanner: rule-based-scanner

```text
size_t num_bits_returned = outlen * 8;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | providers/implementations/rands/drbg_hash.c:80 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 513. 整数运算可能溢出

- Finding ID: `902e053e23c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/record/tls_pad.c:78`
- Scanner: rule-based-scanner

```text
const size_t overhead = 1 /* padding length byte */  + mac_size;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/record/tls_pad.c:78 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 514. 整数运算可能溢出

- Finding ID: `e8af02d7f103`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/record/tls_pad.c:124`
- Scanner: rule-based-scanner

```text
size_t overhead = ((block_size == 1) ? 0 : 1) /* padding length byte */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/record/tls_pad.c:124 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 515. 整数运算可能溢出

- Finding ID: `5b76b951443d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/record/tls_pad.c:220`
- Scanner: rule-based-scanner

```text
size_t mac_end = *reclen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/record/tls_pad.c:220 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 516. 整数运算可能溢出

- Finding ID: `657c1617c471`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/s3_cbc.c:178`
- Scanner: rule-based-scanner

```text
size_t bits;          /* at most 18 bits */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/s3_cbc.c:178 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 517. 使用弱加密算法或不安全哈希

- Finding ID: `87aafa923db3`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `ssl/ssl_ciph.c:1790`
- Scanner: rule-based-scanner

```text
enc = "DES(56)";
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_ciph.c:1790 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 518. 使用弱加密算法或不安全哈希

- Finding ID: `902872435a05`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `ssl/ssl_ciph.c:1796`
- Scanner: rule-based-scanner

```text
enc = "RC4(128)";
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_ciph.c:1796 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 519. 整数运算可能溢出

- Finding ID: `ef00cfdd889a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_lib.c:117`
- Scanner: rule-based-scanner

```text
int n = ((int)mdmax) + 1;   /* int to handle PrivMatch(255) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_lib.c:117 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 520. 整数运算可能溢出

- Finding ID: `887841a37c56`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:475`
- Scanner: rule-based-scanner

```text
int min_tls;                /* minimum SSL/TLS protocol version */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:475 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 521. 整数运算可能溢出

- Finding ID: `be9b796eacda`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:476`
- Scanner: rule-based-scanner

```text
int max_tls;                /* maximum SSL/TLS protocol version */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:476 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 522. 整数运算可能溢出

- Finding ID: `52d79a4a5449`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:477`
- Scanner: rule-based-scanner

```text
int min_dtls;               /* minimum DTLS protocol version */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:477 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 523. 整数运算可能溢出

- Finding ID: `78295191f131`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:478`
- Scanner: rule-based-scanner

```text
int max_dtls;               /* maximum DTLS protocol version */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:478 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 524. 整数运算可能溢出

- Finding ID: `cb5a91c75754`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:555`
- Scanner: rule-based-scanner

```text
int ssl_version;            /* what ssl version session info is being kept
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:555 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 525. 整数运算可能溢出

- Finding ID: `b8bdf51b370a`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:594`
- Scanner: rule-based-scanner

```text
long verify_result;         /* only for servers */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:594 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 526. 整数运算可能溢出

- Finding ID: `c0d436a9651b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:600`
- Scanner: rule-based-scanner

```text
unsigned int compress_meth; /* Need to lookup the method */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:600 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 527. 整数运算可能溢出

- Finding ID: `4816641cbc71`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:602`
- Scanner: rule-based-scanner

```text
unsigned long cipher_id;    /* when ASN.1 loaded, this needs to be used to
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:602 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 528. 整数运算可能溢出

- Finding ID: `ef7628f26834`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:604`
- Scanner: rule-based-scanner

```text
unsigned int kex_group;      /* TLS group from key exchange */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:604 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 529. 整数运算可能溢出

- Finding ID: `2cbb25433478`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:616`
- Scanner: rule-based-scanner

```text
size_t ticklen;      /* Session ticket length */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:616 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 530. 整数运算可能溢出

- Finding ID: `71c9a1241086`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:822`
- Scanner: rule-based-scanner

```text
unsigned int secbits;    /* Bits of security (from SP800-57) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:822 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 531. 整数运算可能溢出

- Finding ID: `ec15ade38155`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:824`
- Scanner: rule-based-scanner

```text
int mintls;              /* Minimum TLS version, -1 unsupported */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:824 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 532. 整数运算可能溢出

- Finding ID: `177e70929be9`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:825`
- Scanner: rule-based-scanner

```text
int maxtls;              /* Maximum TLS version (or 0 for undefined) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:825 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 533. 整数运算可能溢出

- Finding ID: `63bd461e33a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:826`
- Scanner: rule-based-scanner

```text
int mindtls;             /* Minimum DTLS version, -1 unsupported */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:826 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 534. 整数运算可能溢出

- Finding ID: `9f5b66c103c0`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:827`
- Scanner: rule-based-scanner

```text
int maxdtls;             /* Maximum DTLS version (or 0 for undefined) */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:827 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 535. 整数运算可能溢出

- Finding ID: `a12baec37e83`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:886`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_connect;       /* SSL new conn - started */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:886 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 536. 整数运算可能溢出

- Finding ID: `ac1b8b40a06b`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:887`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_connect_renegotiate; /* SSL reneg - requested */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:887 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 537. 整数运算可能溢出

- Finding ID: `80c5e082c122`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:888`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_connect_good;  /* SSL new conne/reneg - finished */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:888 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 538. 整数运算可能溢出

- Finding ID: `1ed3230a4f48`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:889`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_accept;        /* SSL new accept - started */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:889 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 539. 整数运算可能溢出

- Finding ID: `192db51f8948`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:890`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_accept_renegotiate; /* SSL reneg - requested */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:890 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 540. 整数运算可能溢出

- Finding ID: `0457313fa972`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:891`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_accept_good;   /* SSL accept/reneg - finished */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:891 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 541. 整数运算可能溢出

- Finding ID: `6f4f21b4c7a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:892`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_miss;          /* session lookup misses */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:892 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 542. 整数运算可能溢出

- Finding ID: `55a9844b0525`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:893`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_timeout;       /* reuse attempt on timeouted session */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:893 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 543. 整数运算可能溢出

- Finding ID: `4a4ed6d0af07`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:894`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_cache_full;    /* session removed due to full cache */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:894 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 544. 整数运算可能溢出

- Finding ID: `3acbbdda06ef`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:895`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_hit;           /* session reuse actually done */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:895 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 545. 整数运算可能溢出

- Finding ID: `abf84a581373`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:896`
- Scanner: rule-based-scanner

```text
TSAN_QUALIFIER int sess_cb_hit;        /* session-id that was not in
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:896 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 546. 整数运算可能溢出

- Finding ID: `77e99ad51b20`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:1263`
- Scanner: rule-based-scanner

```text
size_t init_num;               /* amount read/written */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:1263 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 547. 整数运算可能溢出

- Finding ID: `c5aea368a9a8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:1264`
- Scanner: rule-based-scanner

```text
size_t init_off;               /* amount read/written */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:1264 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 548. 整数运算可能溢出

- Finding ID: `15b4d868ae69`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:1443`
- Scanner: rule-based-scanner

```text
int hit;                    /* reusing a previous session */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:1443 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 549. 整数运算可能溢出

- Finding ID: `33916d4a9d81`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:1834`
- Scanner: rule-based-scanner

```text
int nid; /* NID of public key algorithm */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:1834 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 550. 整数运算可能溢出

- Finding ID: `335db30f38cb`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:1912`
- Scanner: rule-based-scanner

```text
size_t link_mtu;      /* max on-the-wire DTLS packet size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:1912 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 551. 整数运算可能溢出

- Finding ID: `30f88d986ab8`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:1913`
- Scanner: rule-based-scanner

```text
size_t mtu;           /* max DTLS packet size */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:1913 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 552. 整数运算可能溢出

- Finding ID: `71d566b0f82e`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/ssl_local.h:2129`
- Scanner: rule-based-scanner

```text
int comp_id;                /* The identifier byte for this compression
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/ssl_local.h:2129 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 553. 整数运算可能溢出

- Finding ID: `a01125c27171`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/statem/statem_lib.c:2352`
- Scanner: rule-based-scanner

```text
size_t tbslen = 2 * SSL3_RANDOM_SIZE + paramlen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/statem/statem_lib.c:2352 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 554. 整数运算可能溢出

- Finding ID: `1383ac29bea5`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/t1_lib.c:2533`
- Scanner: rule-based-scanner

```text
int md_id = *psig_nids++;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/t1_lib.c:2533 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 555. 整数运算可能溢出

- Finding ID: `66a1bca971f1`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/t1_lib.c:2534`
- Scanner: rule-based-scanner

```text
int sig_id = *psig_nids++;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/t1_lib.c:2534 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 556. 整数运算可能溢出

- Finding ID: `3c098f1a854d`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/t1_trce.c:747`
- Scanner: rule-based-scanner

```text
size_t plen = *ext++;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/t1_trce.c:747 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 557. 整数运算可能溢出

- Finding ID: `614bd5214921`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `ssl/t1_trce.c:1222`
- Scanner: rule-based-scanner

```text
size_t msglen = *pmsglen;
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | ssl/t1_trce.c:1222 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |

### 558. 整数运算可能溢出

- Finding ID: `8bd6a3810058`
- Category: Integer Overflow
- Severity: Medium
- Confidence: Low
- Location: `util/check-format-test-negatives.c:65`
- Scanner: rule-based-scanner

```text
int x; /* just decls in block */
```

Scanner evidence: 规则 `integer-overflow` 命中了高风险代码模式。

Recommendation: 乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 运算结果可能溢出; 溢出导致安全相关逻辑错误; 验证整数溢出是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | util/check-format-test-negatives.c:65 |
| 存在整型运算操作 | Supported | rule-based-scanner | 规则 `integer-overflow` 命中了高风险代码模式。 |
| 运算结果可能溢出 | Unknown | - | - |
| 溢出导致安全相关逻辑错误 | Unknown | - | - |
| 验证整数溢出是否可利用 | Unknown | - | - |
