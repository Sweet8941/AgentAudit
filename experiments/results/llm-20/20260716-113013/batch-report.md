# AgentAudit-LookSec 批量评测报告

- 目标总数：20
- 已扫描：20
- 已跳过：0
- 失败：0
- 候选风险总数：5594
- 严重等级分布：Critical=265, High=1173, Medium=4074, Low=82
- LLM 调用：306
- LLM 费用（CNY）：1.3318

## 扫描器状态

gitleaks:completed=20, rule-based-scanner:completed=20, semgrep:completed=20

## 项目结果

| 状态 | 项目 | 源码文件 | 风险 | High+ | 证据图 | 迭代 | 搜索 | 已验证 | 复核 | 验证 | LLM 调用 | 费用 | HTML 报告 | 说明 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| scanned | OpenVPN | 298 | 224 | 39 | 224 | 15 | 3 | 0 | 3 | 15 | 9 | 0.0444 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\openvpn\audit-report.html` | Scan completed. |
| scanned | MacCMS v10 | 511 | 424 | 130 | 424 | 15 | 3 | 0 | 7 | 3 | 26 | 0.1171 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\maccms-v10\audit-report.html` | Scan completed. |
| scanned | Django | 2802 | 600 | 134 | 600 | 15 | 3 | 0 | 5 | 0 | 27 | 0.1215 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\django\audit-report.html` | Scan completed. |
| scanned | Flask | 63 | 8 | 3 | 8 | 15 | 1 | 0 | 5 | 5 | 9 | 0.0442 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\flask\audit-report.html` | Scan completed. |
| scanned | FastAPI | 561 | 44 | 17 | 44 | 15 | 3 | 0 | 6 | 6 | 9 | 0.0428 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\fastapi\audit-report.html` | Scan completed. |
| scanned | Express | 109 | 6 | 0 | 6 | 14 | 0 | 0 | 6 | 0 | 9 | 0.0397 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\express\audit-report.html` | Scan completed. |
| scanned | Axios | 151 | 38 | 3 | 38 | 15 | 1 | 0 | 6 | 1 | 9 | 0.0326 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\axios\audit-report.html` | Scan completed. |
| scanned | Laravel Framework | 1449 | 93 | 54 | 93 | 15 | 3 | 0 | 6 | 2 | 27 | 0.0875 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\laravel-framework\audit-report.html` | Scan completed. |
| scanned | WordPress Develop | 2757 | 441 | 123 | 441 | 15 | 3 | 0 | 7 | 0 | 9 | 0.0433 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\wordpress-develop\audit-report.html` | Scan completed. |
| scanned | Spring Framework | 7534 | 93 | 11 | 93 | 15 | 3 | 0 | 6 | 0 | 15 | 0.0634 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\spring-framework\audit-report.html` | Scan completed. |
| scanned | Apache Struts | 1939 | 70 | 5 | 70 | 15 | 2 | 0 | 6 | 1 | 9 | 0.0352 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\apache-struts\audit-report.html` | Scan completed. |
| scanned | Gogs | 440 | 83 | 8 | 83 | 15 | 3 | 0 | 6 | 4 | 15 | 0.0533 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\gogs\audit-report.html` | Scan completed. |
| scanned | Gitea | 2146 | 174 | 22 | 174 | 15 | 3 | 0 | 6 | 1 | 27 | 0.1066 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\gitea\audit-report.html` | Scan completed. |
| scanned | Kubernetes | 10402 | 270 | 52 | 270 | 15 | 3 | 0 | 4 | 15 | 24 | 0.1070 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\kubernetes\audit-report.html` | Scan completed. |
| scanned | HashiCorp Vault | 3613 | 373 | 242 | 373 | 15 | 3 | 0 | 4 | 16 | 25 | 0.1217 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\hashicorp-vault\audit-report.html` | Scan completed. |
| scanned | Ansible | 1741 | 148 | 80 | 148 | 15 | 3 | 0 | 4 | 6 | 9 | 0.0445 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\ansible\audit-report.html` | Scan completed. |
| scanned | curl | 769 | 442 | 94 | 442 | 15 | 3 | 0 | 3 | 12 | 9 | 0.0410 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\curl\audit-report.html` | Scan completed. |
| scanned | OpenSSL | 1803 | 616 | 135 | 616 | 15 | 3 | 0 | 3 | 18 | 9 | 0.0445 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\openssl\audit-report.html` | Scan completed. |
| scanned | Redis | 610 | 964 | 170 | 964 | 15 | 3 | 0 | 5 | 0 | 21 | 0.1043 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\redis\audit-report.html` | Scan completed. |
| scanned | Apache HTTP Server | 485 | 483 | 116 | 483 | 15 | 3 | 0 | 3 | 15 | 9 | 0.0372 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-113013\targets\apache-http-server\audit-report.html` | Scan completed. |
