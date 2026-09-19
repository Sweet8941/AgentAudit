# 六目标安全审计 Baseline 最终实验报告

Run ID：`20260717-011207-v4pro-baseline6-r1`

## 技术摘要

本轮实验完成了 Django、Express、Gogs 三个项目的漏洞版与修复版共六个固定目标。DeepAudit 使用 DeepSeek 官方 `deepseek-v4-pro` 完成 6/6；AgentAudit-LookSec 从已完成的十目标深扫中提取相同六目标，完成 6/6；Sandyaa 官方 CLI 使用 DeepSeek 官方 Anthropic-compatible 端点时 6/6 退出码为 1，因此只能形成兼容性结论，检测结果记为 N/A。

按“目标 CVE 行为 + 文件/函数/数据流证据”的保守规则，DeepAudit 明确命中 Express 的 CVE-2024-29041，得到 1/3 的目标 CVE 命中；Django 和 Gogs 的报告没有建立目标漏洞链。AgentAudit-LookSec 六目标报告没有形成三个目标 CVE 的可计分命中，得到 0/3。两者修复版均未报告同一目标 CVE，因此目标 CVE 负对照误报为 0/3。这个结果仅是三个已知 CVE 的命中观察，不是正式 Recall，更不能据此计算完整 Precision 或 F1。

## 相同六目标的运行结果

| 系统 | 完成 | 失败/超时 | 有效运行时间 | 候选 Finding | 系统自身标记 verified | 目标 CVE 命中 | 修复版同 CVE 误报 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AgentAudit-LookSec | 6/6 | 0/6 | 约 135 分钟的目标活跃扫描时间 | 1,957 | 0 | 0/3 | 0/3 |
| DeepAudit | 6/6 | 0/6 | 5,632 秒，约 94 分钟 | 107 | 9 | 1/3 | 0/3 |
| Sandyaa official | 0/6 | 6/6 | 9,448 秒，约 157 分钟 | N/A | N/A | N/A | N/A |

候选数不可直接横向排名。AgentAudit-LookSec 汇总规则扫描器、Semgrep、CodeQL、Joern、语言工具及依赖工具结果；DeepAudit 使用另一套生成、聚合和去重语义。候选总量反映输出规模，不代表确认漏洞数量或准确率。

## 目标级结果

| 项目与版本 | 角色 | AgentAudit-LookSec：秒 / 候选 / 目标 CVE | DeepAudit：秒 / 候选 / verified / 目标 CVE | Sandyaa |
| --- | --- | --- | --- | --- |
| Django 4.0.3 | 漏洞版 | 1,135 / 837 / 未命中 | 1,577 / 18 / 1 / 未命中 | exit 1，38 秒 |
| Django 4.0.4 | 修复版 | 1,137 / 835 / 无同 CVE 误报 | 651 / 19 / 0 / 无同 CVE 误报 | exit 1，23 秒 |
| Express 4.19.1 | 漏洞版 | 370 / 6 / 未命中 | 1,098 / 10 / 6 / **命中 CVE-2024-29041** | exit 1，20 秒 |
| Express 4.19.2 | 修复版 | 498 / 6 / 无同 CVE 误报 | 811 / 20 / 2 / 无同 CVE 误报 | exit 1，9,331 秒 |
| Gogs 0.13.3 | 漏洞版 | 2,522 / 94 / 未命中 | 660 / 16 / 0 / 未命中 | exit 1，20 秒 |
| Gogs 0.13.4 | 修复版 | 2,435 / 179 / 无同 CVE 误报 | 835 / 24 / 0 / 无同 CVE 误报 | exit 1，16 秒 |

## 三个项目对的 CVE 匹配

### Django：两套系统均未建立 CVE-2022-28346 的别名注入链

真值漏洞是 `QuerySet.annotate()`、`aggregate()` 和 `extra()` 中不受信任列别名引发的 SQL 注入，修复版增加别名限制。AgentAudit-LookSec 报告包含大量宽泛 SQL 类候选，但没有证明受影响别名从输入到 SQL 编译的链路；DeepAudit 的 `RawSQL/extra_select` 观察也没有建立目标行为与补丁边界。因此二者均不计命中。宽泛 SQL 候选同时存在于修复版，但由于没有声明目标 CVE 行为，也不计作“同 CVE 修复版误报”。

### Express：DeepAudit 命中 CVE-2024-29041，AgentAudit-LookSec 未命中

DeepAudit 在 4.19.1 报告中明确给出 `res.location()`、开放重定向、CVE-2024-29041 和受影响源码位置，满足本实验匹配规则；4.19.2 中没有同一漏洞声明。AgentAudit-LookSec 的两个 Express 版本都只输出五项 GitHub Actions 可变引用和一项明文 HTTP 使用，没有覆盖 `res.location()`，因此不计命中。

### Gogs：两套系统均未建立 CVE-2025-64111 的符号链接写入链

真值要求识别“符号链接路径检查绕过 → 写入仓库 `.git/config` → 可能命令执行”的行为。两套报告虽包含通用文件、路径或命令风险，但均未形成该目标链，因此不计命中。AgentAudit-LookSec 修复版候选数高于漏洞版，主要受工具覆盖差异影响：漏洞版 gosec 失败，修复版 gosec 完成，不能将 94 对 179 解释为修复后更不安全。

## Sandyaa 的结果是兼容性失败，不是检测能力为零

Sandyaa 官方 CLI 没有产生六目标可比较结果。DeepSeek V4 Pro Anthropic-compatible 端点返回 Markdown 自然语言，而 Sandyaa 的策略分析阶段要求结构化 JSON，日志出现：

> Could not parse model response as JSON (likely truncated or non-JSON output)

Express 修复版运行 9,331 秒后在 `ContextAnalyzer` 阶段失败，其余五个目标在 Claude CLI 初始化或上下文分析阶段 16–38 秒内失败。实验协议禁止使用模拟器代替官方实现，因此 Sandyaa 的候选数、命中率、误报率、Precision、Recall 和 F1 全部记为 N/A。

## 方法与指标定义

- **候选 Finding**：系统输出并进入报告的安全候选；不等于真实漏洞。
- **系统自身标记 verified**：沿用系统输出字段，仅描述该系统的内部状态，不自动等同独立真值。
- **目标 CVE 命中**：漏洞版报告必须识别目标行为，并给出相符的文件、函数或数据流证据；只出现相同漏洞类别不计命中。
- **修复版同 CVE 误报**：修复版报告仍声明同一目标行为或同一漏洞链。
- **目标 CVE 命中率**：命中的目标 CVE 数除以三个固定 CVE。它是小样本已知漏洞观察，不等同完整 Recall。

未绘制候选数量对比图，因为不同系统的候选生成和去重语义不同，柱状图会强化不可比较的数量差异。目标级精确值用表格呈现更符合本实验的审计目的。

## 与自研系统十目标成果的关系

六目标比较取自 AgentAudit-LookSec 的正式十目标深扫 Campaign `deep5-20260716-135012-a307b4`。该 Campaign 完成 10/10、失败 0，产生 3,012 个候选、3,012 张证据义务图、8,307 条证据台账记录、257 次成本感知动作和 16 次 MCTS 搜索；Auditor/Critic/Judge 共调用 DeepSeek 官方 `deepseek-v4-pro` 499 次，内部计费 ¥4.8223。上述数字证明完整工作流确实运行，但不构成准确率证明。

## 限制与稳健性检查

- 每个项目只标注一个目标 CVE，其他候选尚未逐项形成完整真值标签。
- DeepAudit 的 9 个 verified 中只有 Express 目标 CVE 可按当前规则计分；其他 verified 不能自动当作真阳性。
- AgentAudit-LookSec 的 Gogs 两版本工具覆盖不一致，不能依据候选数做漏洞版/修复版差分结论。
- Sandyaa 无有效输出，不能纳入检测能力排序。
- 三项目样本过小，不能宣称系统在所有语言和漏洞类型上具有统计优势。

## 最终结论与后续建议

本轮 baseline 能够支持三项结论：DeepAudit 在相同六目标上可运行并明确命中一个目标 CVE；AgentAudit-LookSec 的完整多工具、多智能体与证据工作流可运行，但本轮三个目标 CVE 均未形成可计分命中；Sandyaa 官方 CLI 与当前 DeepSeek V4 Pro Anthropic-compatible 返回格式不兼容。答辩时应强调自研系统的工程完整性、证据治理、成本路径、有限深度搜索和可追溯报告，同时如实承认已知 CVE 定向命中能力仍需增强。

若继续改进，优先增加 CVE/补丁差分引导和针对已知安全公告的检索匹配，而不是继续扩大候选总量。正式 Precision、Recall 和 F1 只能在逐 Finding 独立标注后计算。

## 证据索引

- 机器可读归一化结果：`experiments/results/baselines/20260717-011207-v4pro-baseline6-r1-analysis.json`
- DeepAudit：`experiments/results/baselines/deepaudit-v4pro/20260717-011207-v4pro-baseline6-r1/`
- Sandyaa：`experiments/results/baselines/sandyaa-official/20260717-011207-v4pro-baseline6-r1/`
- AgentAudit-LookSec：`reports/api/campaigns/deep5-20260716-135012-a307b4/`
- 固定目标：`targets/evaluation-baseline-3-pairs.json`
- 真值说明：`docs/deep5-ground-truth.md`

