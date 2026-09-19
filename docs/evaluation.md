# AgentAudit-LookSec 最终实验与评价说明

> 状态日期：2026-07-17。本文只记录已经结束且存在原始工件的实验。

## 1. 实验分层

本项目使用四类实验回答不同问题，不能把它们混成一个准确率数字。

| 层级 | 实验 | 回答的问题 | 不能证明什么 |
| --- | --- | --- | --- |
| 软件验收 | pytest、P0 Docker 正负对照 | 代码与三类受控 Oracle 是否按门槛工作 | 对真实开源项目的整体准确率 |
| 兼容性 | 历史 20 项零 LLM | 扫描器、报告和批量链路能否覆盖多项目 | 多智能体能力和 CVE 命中率 |
| 完整工作流 | 历史 20 项 LLM、Deep-5 十目标 | LLM、证据图、成本路径和有限搜索是否真实运行 | 所有候选都是真漏洞 |
| Baseline | Django/Express/Gogs 六目标 | 相同漏洞/修复版本上目标 CVE 是否命中 | 所有漏洞类型上的完整 Precision/Recall/F1 |

## 2. 软件与 P0 验收

- 全量回归：302 passed，1 个 Starlette/httpx 弃用警告；
- P0 状态：`passed`；
- SQL 注入、命令注入、路径遍历漏洞正例：3/3 `verified`；
- 对应安全对照：3/3 保持非 `verified`；
- baseline、attack、Oracle、result、PoC、Docker 日志和 cleanup record 完整；
- 清理结果满足受管容器和镜像不存在。

证据：`reports/p0-acceptance/acceptance-summary.json`。

## 3. Deep-5 补丁边界 Harness

Django CVE-2022-28346、Express CVE-2024-29041、Struts CVE-2024-53677、Gogs CVE-2025-64111 和 Apache HTTP Server CVE-2021-41773/42013 的容器化补丁边界检查为 5/5 passed。容器使用 `--network none`、只读挂载、`--cap-drop ALL` 和 `no-new-privileges`，并记录清理成功。

该实验只证明漏洞版与修复版确实跨越官方补丁边界，不等价于五个项目都完成网络级远程利用。

证据：`reports/deep5-harness/20260716-final/harness-summary.json`。

## 4. 历史 20 项零 LLM 兼容性运行

| 指标 | 结果 |
| --- | ---: |
| 完成 / 失败 | 20 / 0 |
| 候选 Finding | 5,542 |
| LLM 调用 / 费用 | 0 / ¥0 |
| Rules / Gitleaks | 20/20 completed |
| Semgrep | 19 completed / 1 failed |

这组数据证明零 LLM 情况下仍能完成仓库扫描、工具聚合、证据结构和报告生成。它不体现 Auditor/Critic/Judge，也不应作为多智能体创新性实验。

证据：`experiments/results/historical-20/20260716-final/batch-report.json`。

## 5. 历史 20 项 LLM 完整工作流

正式 LLM-20 于 2026-07-16 完成 20/20、失败 0，用时约 1 小时 39 分 41 秒：

- 候选 Finding：5,594；
- Evidence Graph：5,594；
- 成本感知动作：299；
- Beam/MCTS：52；
- LLM 调用：306；
- 输入 / 输出 tokens：523,718 / 133,854；
- 内部计费：¥1.3318。

该批角色路由为讯飞 `astron-code-latest` Auditor 103 次、DeepSeek `deepseek-v4-flash` Critic 102 次、DeepSeek `deepseek-v4-pro` Judge 101 次。它证明三个角色均真实调用，但不是“全部模型均走 DeepSeek 官方”的实验；全部统一 DeepSeek 官方的证据来自后续十目标 Campaign。

证据：`experiments/results/llm-20/20260716-113013/`。

## 6. Deep-5 十目标统一 DeepSeek 深扫

Campaign `deep5-20260716-135012-a307b4` 使用五个项目的漏洞版和修复版，共十目标，统一 Research 模式和 DeepSeek 官方 `deepseek-v4-pro`。

| 指标 | 最终值 |
| --- | ---: |
| 完成 / 失败 | 10 / 0 |
| 候选 Finding | 3,012 |
| Critical / High / Medium / Low | 19 / 574 / 2,183 / 236 |
| Evidence Graph / Ledger | 3,012 / 8,307 |
| 成本感知动作 | 257 |
| MCTS 运行 | 16 |
| LLM 调用 | 499 |
| 输入 / 输出 tokens | 1,088,852 / 259,385 |
| 内部计费 | ¥4.8223 |

角色分布：Auditor 78、Critic 219、Judge 202。CodeQL 10/10 completed；Joern 6 completed、4 skipped；Semgrep 9 completed、1 failed；gosec 1 completed、1 failed、8 skipped。

创新性证据是真实工件而非概念描述：每个候选具有证据义务图，成本调度产生动作与 reward，复杂候选触发有限 MCTS，三角色调用写入共享账本。但最终平均证据覆盖率低于初始值，16 次 MCTS 均未记录收敛，因此创新机制“已运行”不等于“已证明稳定提升准确率”。

证据：`reports/api/campaigns/deep5-20260716-135012-a307b4/`。

## 7. 六目标 baseline

Run ID：`20260717-011207-v4pro-baseline6-r1`。

比较只使用相同的 Django 4.0.3/4.0.4、Express 4.19.1/4.19.2、Gogs 0.13.3/0.13.4。目标 CVE 分别为 CVE-2022-28346、CVE-2024-29041、CVE-2025-64111。

| 系统 | 完成 | 候选 | 自身 verified | 目标 CVE 命中 | 修复版同 CVE 误报 |
| --- | ---: | ---: | ---: | ---: | ---: |
| AgentAudit-LookSec | 6/6 | 1,957 | 0 | 0/3 | 0/3 |
| DeepAudit | 6/6 | 107 | 9 | 1/3 | 0/3 |
| Sandyaa official | 0/6 | N/A | N/A | N/A | N/A |

DeepAudit 唯一可计分命中是 Express CVE-2024-29041；其报告明确给出 `res.location()`、开放重定向和受影响位置。Django 的泛化 RawSQL 观察没有建立别名注入链，Gogs 没有建立符号链接到 `.git/config` 写入链。

AgentAudit-LookSec 在相同六目标中完整运行工具、证据、成本和 LLM 流程，但没有形成三个目标 CVE 的可计分命中。Express 两个版本的六项候选均与目标 CVE 无关；Django 和 Gogs 只有泛化同类别风险，证据不足。

Sandyaa 官方 CLI 六目标均 exit code 1。根因是 DeepSeek V4 Pro Anthropic-compatible 端点返回 Markdown 自然语言，而 Sandyaa 期望结构化 JSON；其检测指标记为 N/A，不用模拟器替代。

完整报告：[baseline-experiment-report.md](baseline-experiment-report.md)。

## 8. 指标定义

- **完成率**：产生状态和最终报告的目标数 / 固定目标数。
- **候选 Finding**：系统报告中的候选，不等于真阳性。
- **目标 CVE 命中**：漏洞版识别目标行为并给出相符文件、函数或数据流证据。
- **修复版同 CVE 误报**：修复版仍声明同一目标行为或漏洞链。
- **Precision**：被计入的发现中真实漏洞所占比例。
- **Recall**：真值集中被系统检出的漏洞比例。
- **F1**：Precision 与 Recall 的调和平均。

当前只完成三个目标 CVE 的匹配，没有完成所有候选的 Finding 级真值标注，因此不发布完整 Precision、Recall 或 F1。1/3 和 0/3 只称为“小样本目标 CVE 命中率”。

## 9. 可以和不可以得出的结论

可以得出：

- 自研系统可以稳定完成单任务、20 项批量和十目标持久化深扫；
- P0 三类受控 Oracle 和五对补丁边界 harness 有真实 Docker 工件；
- 证据图、成本路径、MCTS 和多智能体调用在真实批次中被触发并记录；
- DeepAudit 在相同六目标上明确命中一个目标 CVE；
- Sandyaa 官方 CLI 与当前 DeepSeek 返回格式不兼容。

不能得出：

- 候选越多，检测能力越强；
- 自研系统已经全面优于 DeepAudit；
- Sandyaa 检测能力为零；
- 已经得到完整 Precision、Recall 或 F1；
- 当前三项目结论适用于所有开源项目。

## 10. 最终实验工件

| 工件 | 路径 |
| --- | --- |
| P0 验收 | `reports/p0-acceptance/acceptance-summary.json` |
| Deep-5 Docker harness | `reports/deep5-harness/20260716-final/harness-summary.json` |
| 零 LLM 20 项 | `experiments/results/historical-20/20260716-final/` |
| LLM-20 | `experiments/results/llm-20/20260716-113013/` |
| 十目标 Deep-5 | `reports/api/campaigns/deep5-20260716-135012-a307b4/` |
| 六目标归一化 JSON | `experiments/results/baselines/20260717-011207-v4pro-baseline6-r1-analysis.json` |
| DeepAudit 原始输出 | `experiments/results/baselines/deepaudit-v4pro/20260717-011207-v4pro-baseline6-r1/` |
| Sandyaa 原始输出 | `experiments/results/baselines/sandyaa-official/20260717-011207-v4pro-baseline6-r1/` |
