# 最终文档与 Baseline 收口设计

## 目标

以 2026-07-17 已完成的十目标深度扫描、P0 验收、Deep-5 Docker 正负对照和六目标 baseline 为唯一事实来源，形成可提交、可答辩、可追溯的最终文档集，并删除不再具有交付价值的过程稿。

## 不可变边界

- 不修改 `E:\Semester6\小学期\系统设计.md`。
- 保留题目、实验要求 PDF、ZIP 备份、attachments、原始扫描结果、日志和验证工件。
- Sandyaa 官方结果记为 `N/A（兼容性失败）`，不得记为检测能力为零，不得用模拟器补位。
- Finding 数量只表示候选规模；目标 CVE 命中、修复版同漏洞误报、Precision、Recall 和 F1 必须使用独立真值标签。
- 所有系统比较只使用 Django、Express、Gogs 的相同漏洞/修复版本六目标。
- 不宣称尚未计算的正式 Precision、Recall 或 F1。

## 正式文档结构

仓库以以下文件为权威入口：

- `README.md`：项目定位、入口、最新状态和文档导航。
- `docs/system-delivery-guide.md`：架构、工作流、功能矩阵、漏洞类型、Multi-Agent 与工具集。
- `docs/current-status.md`：最终验收状态和证据索引。
- `docs/evaluation.md`：实验口径、十目标深扫和 baseline 结论。
- `docs/baseline-experiment-report.md`：六目标 baseline 专项技术报告。
- `docs/presentation-reference.md`：与最终实现和实验结果一致的 PPT 内容。
- `docs/llm.md`：DeepSeek 配置、费用台账和 Sandyaa 兼容性边界。

小学期目录新增或重建：

- `工作报告.md`：面向提交的完整工作报告。
- `项目现状与验收说明.md`：最终交付结论、证据路径和限制。
- `配置情况文档.md`：运行配置、模型、服务商、工具和启动方法。

## 数据归一化

最终统计分为四层：

1. 软件质量：测试数量、P0 状态、Docker 状态。
2. 自研系统十目标：完成率、候选数、严重度、LLM 调用与费用、工具降级和创新机制工件。
3. 六目标 baseline：每目标状态、时间、候选数、自身验证数、目标 CVE 匹配和修复版负对照。
4. 兼容性：Sandyaa 官方 CLI 的退出码、失败阶段、耗时和不可比较原因。

## 清理范围

删除小学期目录中的 `1.md`、`deepaudit.md`、`handoff.md` 和 `OpenCode-DeepAudit-Sandyaa-V4Pro六目标并行重跑指南.md`。删除仓库中已完成使命的旧 baseline 启动指南和旧 Superpowers 计划/设计文档；保留当前收口设计、当前计划和全部实验原始数据。

## 验证

- 机器解析所有引用的 JSON，并重新计算汇总数字。
- 检查六个 DeepAudit 与六个 Sandyaa 目标工件完整性。
- 检查 Markdown 链接、过时状态词和禁止表述。
- 确认 `系统设计.md` 哈希未变化。
- 运行全量测试并记录真实结果。
