# AgentAudit-LookSec 当前状态与验收结论

> 本文是系统状态和对外表述的主要事实来源。  
> 状态日期：2026-07-17。正式十目标深度扫描、P0 验收和六目标 baseline 均已结束；本文只记录最终工件支持的结论。

## 1. 状态术语

| 状态 | 含义 |
| --- | --- |
| 已实现 | 存在完整、可调用的代码路径 |
| 已测试 | 存在相应自动化测试覆盖 |
| 已实测 | 存在真实工具、Docker 或报告工件 |
| 已验收 | 满足明确、可复核的验收门槛 |
| 进行中 | 当前任务尚未完成，不能形成最终结论 |
| 规划中 | 尚未形成完整可运行实现 |

“已接入工具”不等于“本次扫描已运行工具”，“产生 Finding”不等于“发现真实漏洞”，“任务正在运行”不等于“实验已完成”。

## 2. 总体结论

AgentAudit-LookSec 已形成完整的本地安全审计系统主体：

- 仓库理解；
- 多工具发现；
- 多语言程序分析；
- Finding 治理；
- Evidence Graph/Ledger；
- RAG；
- 可选多智能体复核；
- 成本感知证据循环；
- Beam/MCTS 有限搜索；
- Safe Validation；
- Docker Runtime；
- 三类受控自动利用 Oracle；
- 多格式报告；
- SQLite 和 JSONL；
- Web 单项目任务；
- 持久化多目标批次；
- 实时事件、共享预算、暂停和恢复。

系统主体可以用于本地单用户演示、受控项目审计、代码研究和正式实验执行。

## 3. 已实现能力

### 3.1 入口与任务

- CLI 单项目扫描；
- CLI manifest batch；
- FastAPI 控制台；
- Web 单项目后台任务；
- 独立持久化 Campaign Worker；
- 父批次和子目标状态；
- 任务事件和 WebSocket；
- 当前项目结束后暂停；
- 从未完成目标恢复；
- 运行中预算上调。

### 3.2 仓库理解

- 本地目录和 Git URL；
- `.agentauditignore`；
- 多语言文件识别；
- 依赖和框架识别；
- 入口和符号发现；
- Python AST；
- 多语言 Tree-sitter；
- 轻量数据流；
- Runtime 画像。

### 3.3 扫描与工具

- 内置规则；
- Semgrep；
- Bandit；
- Gitleaks；
- TruffleHog 适配器；
- OSV；
- pip-audit；
- npm audit；
- Composer audit；
- Gosec；
- ESLint Security；
- CodeQL；
- Joern；
- Trivy；
- Syft；
- Grype；
- Nuclei；
- Playwright 探测。

工具实际可用性取决于本机安装、目标语言、构建条件和超时。本次是否成功执行必须查看项目报告中的 ScannerResult。

### 3.4 证据与复核

- 路径过滤；
- 低价值噪声过滤；
- 跨工具去重；
- Triage；
- 启发式 Review；
- Auditor/Critic/Judge；
- Evidence Obligation Graph；
- Evidence Ledger；
- CostAwareScheduler；
- Evidence Loop；
- Beam Search；
- MCTS；
- 迭代、Reward 和覆盖率记录。

### 3.5 验证与报告

- 安全验证脚本；
- Dockerfile/compose/run/probe 工件；
- Compose 危险配置检查；
- Runtime build/start/wait/health/log/cleanup；
- SQL 注入、命令注入、路径遍历专属 Oracle；
- JSON、Markdown、HTML、PDF、SARIF；
- SQLite；
- 批次报告；
- 报告动态渲染和安全文件读取。

## 4. 已验收系统边界

### 4.1 P0 自动利用

P0 的验收重点不是“脚本返回 0”，而是：

1. 漏洞正例产生对应 Finding；
2. 目标服务真实启动；
3. baseline 和 attack 被保存；
4. 漏洞类型专属 Oracle 通过；
5. PoC 与 Oracle 判据一致；
6. 修复或安全对照保持非 `Verified`；
7. Docker 日志和 cleanup record 完整；
8. 运行结束后无受管容器或临时网络残留。

当前受控范围：

| 类型 | 强验证方法 |
| --- | --- |
| SQL 注入 | 结构化 baseline/attack 差分；普通错误和长度差不通过 |
| 命令注入 | 容器内随机 Canary |
| 路径遍历 | 容器内随机 Marker |

对应正负对照和验收工件保存在 `reports/p0-acceptance/` 等验收目录。

### 4.2 状态合并

验证状态必须遵循强度顺序，不能被后续较弱状态覆盖。`verified`、`attempted`、`reachable` 和 `prepared` 的合并逻辑由编排器和批量路径共同使用。

### 4.3 Docker 安全

- 只允许回环目标；
- 只操作 AgentAudit 管理容器；
- 检查 privileged、host network/PID、Docker socket、host device 和危险 capability；
- 使用项目级运行锁；
- 保存 stop/rm/rmi 和清理后检查；
- 超时或中断时终止子进程树。

## 5. 已测试但需按环境判断的能力

以下能力具有代码和测试，但实际项目效果依赖外部环境：

- CodeQL 多语言数据库创建；
- Joern CPG；
- 大项目构建；
- 复杂 compose；
- Nuclei/Playwright 动态探测；
- TruffleHog；
- 不同服务商 LLM；
- PDF 中文字体；
- 项目专用 Runtime。

文档和答辩中应写成“已接入/已测试”，只有当次报告存在成功工件时才写成“本次已执行”。

## 6. 正式十目标深度扫描已完成

最终 Campaign：`deep5-20260716-135012-a307b4`。

| 指标 | 最终值 |
| --- | ---: |
| 目标 | 10 |
| 完成 / 失败 | 10 / 0 |
| 候选 Finding | 3,012 |
| Critical / High / Medium / Low | 19 / 574 / 2,183 / 236 |
| Evidence Obligation Graph | 3,012 |
| Evidence Ledger 记录 | 8,307 |
| 成本感知动作 | 257 |
| MCTS 运行 | 16 |
| DeepSeek V4 Pro 调用 | 499 |
| 输入 / 输出 Token | 1,088,852 / 259,385 |
| 内部计费 | ¥4.8223 |
| 共享软 / 硬上限 | ¥40 / ¥50 |

角色调用为 Auditor 78、Critic 219、Judge 202。CodeQL 10/10 完成；Joern 6 个完成、4 个大项目按阈值跳过；Semgrep 9 个完成、Struts 修复版 1 个失败；Gogs 漏洞版 gosec 失败、修复版完成。失败或跳过均保留在报告中，没有改写成“未发现漏洞”。

创新机制产生了可审计工件，但也暴露出当前策略的限制：3,012 张证据图中初始平均覆盖率为 0.401，最终平均覆盖率为 0.3719；16 次 MCTS 均未记录收敛，最大深度为 1。因此可以证明机制被真实触发，不能宣称搜索已稳定收敛或必然提高覆盖率。

证据目录：`reports/api/campaigns/deep5-20260716-135012-a307b4/`。

## 7. 六目标 baseline 最终结论

固定比较范围为 Django、Express、Gogs 的漏洞版和修复版，共六目标。

| 系统 | 完成 | 候选 | 自身 verified | 目标 CVE 命中 | 修复版同 CVE 误报 | 结论 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| AgentAudit-LookSec | 6/6 | 1,957 | 0 | 0/3 | 0/3 | 工作流可运行，目标 CVE 定向命中不足 |
| DeepAudit | 6/6 | 107 | 9 | 1/3 | 0/3 | 明确命中 Express CVE-2024-29041 |
| Sandyaa official | 0/6 | N/A | N/A | N/A | N/A | 与当前 DeepSeek 返回格式兼容性失败 |

Sandyaa 六个目标均 exit code 1。Express 修复版运行 9,331 秒后在 ContextAnalyzer 阶段失败，其余五个目标在 16–38 秒内失败。实验协议禁止用模拟器替代，因此其检测指标必须写为 N/A。

完整方法、目标级表和限制见 [Baseline 最终实验报告](baseline-experiment-report.md)。

## 8. 仍不能得出的结论

以下内容仍不能作为最终结论：

1. 3,012、1,957 或 107 个候选均是真实漏洞；
2. DeepAudit 的 9 个内部 verified 均为独立真阳性；
3. 已得到完整 Precision、Recall 或 F1；
4. 三项目结果可推广到所有语言、项目和漏洞类型；
5. 已完成五个参考系统的统一定量比较；
6. 通用网络级漏洞已实现自动利用；
7. 系统已适合公网多租户生产部署。

## 9. 对外表述

推荐表述：

> AgentAudit-LookSec 已实现从仓库理解、多工具扫描、程序分析、证据义务建模、多智能体复核、成本感知补证、安全运行验证到多格式报告的统一审计链路。P0 对 SQL 注入、命令注入和路径遍历的受控正负对照已通过；正式十目标深扫完成 10/10，并真实记录 499 次 DeepSeek V4 Pro 调用、证据图、成本动作和 MCTS 工件。六目标 baseline 表明系统工程链路完整，但本轮三个目标 CVE 均未形成可计分命中，定向漏洞识别仍需增强。

禁止表述：

- 扫描候选已经全部确认为真实漏洞；
- LLM 可以直接确认漏洞；
- HTTP 可达就等于漏洞可利用；
- 所有漏洞类型都已自动利用；
- 所有外部工具都在每次任务中成功运行；
- 已经得到完整 Precision、Recall 或 F1；
- Sandyaa 兼容性失败等于其检测能力为零；
- 已经全面优于所有参考系统；
- 系统已经适合公网多租户生产部署。

## 10. 最终证据索引

1. P0：`reports/p0-acceptance/acceptance-summary.json`；
2. Deep-5 Docker 补丁边界：`reports/deep5-harness/20260716-final/harness-summary.json`；
3. 十目标：`reports/api/campaigns/deep5-20260716-135012-a307b4/batch-report.json`；
4. 六目标归一化：`experiments/results/baselines/20260717-011207-v4pro-baseline6-r1-analysis.json`；
5. Baseline 报告：[baseline-experiment-report.md](baseline-experiment-report.md)。
