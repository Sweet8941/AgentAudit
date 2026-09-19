# AgentAudit-LookSec 批量评测报告

- 目标总数：20
- 已扫描：20
- 已跳过：0
- 失败：0
- 候选风险总数：5598
- 严重等级分布：Critical=265, High=1178, Medium=4073, Low=82
- LLM 调用：254
- LLM 费用（CNY）：1.118

## 扫描器状态

gitleaks:completed=20, rule-based-scanner:completed=20, semgrep:completed=20

## 项目结果

| 状态 | 项目 | 源码文件 | 风险 | High+ | 证据图 | 迭代 | 搜索 | 已验证 | 复核 | 验证 | LLM 调用 | 费用 | HTML 报告 | 说明 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| scanned | OpenVPN | 298 | 224 | 39 | 224 | 15 | 3 | 0 | 0 | 15 | 0 | 0.0000 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\openvpn\audit-report.html` | Scan completed. |
| scanned | MacCMS v10 | 511 | 424 | 130 | 424 | 15 | 3 | 0 | 6 | 0 | 15 | 0.0717 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\maccms-v10\audit-report.html` | Scan completed. |
| scanned | Django | 2802 | 600 | 134 | 600 | 15 | 3 | 0 | 5 | 0 | 30 | 0.1459 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\django\audit-report.html` | Scan completed. |
| scanned | Flask | 63 | 8 | 3 | 8 | 15 | 2 | 0 | 6 | 4 | 12 | 0.0621 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\flask\audit-report.html` | Scan completed. |
| scanned | FastAPI | 561 | 44 | 17 | 44 | 15 | 3 | 0 | 5 | 6 | 3 | 0.0139 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\fastapi\audit-report.html` | Scan completed. |
| scanned | Express | 109 | 6 | 0 | 6 | 15 | 0 | 0 | 5 | 0 | 9 | 0.0399 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\express\audit-report.html` | Scan completed. |
| scanned | Axios | 151 | 38 | 3 | 38 | 15 | 3 | 0 | 6 | 0 | 12 | 0.0443 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\axios\audit-report.html` | Scan completed. |
| scanned | Laravel Framework | 1449 | 93 | 54 | 93 | 15 | 3 | 0 | 5 | 1 | 27 | 0.0900 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\laravel-framework\audit-report.html` | Scan completed. |
| scanned | WordPress Develop | 2757 | 446 | 128 | 446 | 15 | 3 | 0 | 6 | 0 | 18 | 0.0866 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\wordpress-develop\audit-report.html` | Scan completed. |
| scanned | Spring Framework | 7534 | 93 | 11 | 93 | 15 | 3 | 0 | 6 | 0 | 18 | 0.0785 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\spring-framework\audit-report.html` | Scan completed. |
| scanned | Apache Struts | 1939 | 70 | 5 | 70 | 15 | 2 | 0 | 6 | 2 | 9 | 0.0368 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\apache-struts\audit-report.html` | Scan completed. |
| scanned | Gogs | 440 | 83 | 8 | 83 | 15 | 3 | 0 | 6 | 4 | 12 | 0.0448 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\gogs\audit-report.html` | Scan completed. |
| scanned | Gitea | 2146 | 174 | 22 | 174 | 15 | 3 | 0 | 5 | 2 | 21 | 0.0861 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\gitea\audit-report.html` | Scan completed. |
| scanned | Kubernetes | 10402 | 270 | 52 | 270 | 15 | 3 | 0 | 0 | 15 | 18 | 0.0804 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\kubernetes\audit-report.html` | Scan completed. |
| scanned | HashiCorp Vault | 3613 | 371 | 242 | 371 | 15 | 3 | 0 | 1 | 16 | 18 | 0.0865 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\hashicorp-vault\audit-report.html` | Scan completed. |
| scanned | Ansible | 1741 | 149 | 80 | 149 | 15 | 3 | 0 | 3 | 5 | 15 | 0.0745 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\ansible\audit-report.html` | Scan completed. |
| scanned | curl | 769 | 442 | 94 | 442 | 15 | 3 | 0 | 1 | 13 | 3 | 0.0126 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\curl\audit-report.html` | Scan completed. |
| scanned | OpenSSL | 1803 | 616 | 135 | 616 | 15 | 3 | 0 | 0 | 18 | 0 | 0.0000 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\openssl\audit-report.html` | Scan completed. |
| scanned | Redis | 610 | 964 | 170 | 964 | 15 | 3 | 0 | 6 | 1 | 14 | 0.0634 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\redis\audit-report.html` | Scan completed. |
| scanned | Apache HTTP Server | 485 | 483 | 116 | 483 | 15 | 3 | 0 | 0 | 15 | 0 | 0.0000 | `E:\Code\semester6\AgentAudit\1\AgentAudit\experiments\results\llm-20\20260716-112026\targets\apache-http-server\audit-report.html` | Scan completed. |
