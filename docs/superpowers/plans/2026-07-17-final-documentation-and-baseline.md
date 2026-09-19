# Final Documentation and Baseline Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将现有验收与实验成果归一化为最终可提交文档集，新增六目标 baseline 技术报告，并清除已确认的过程稿。

**Architecture:** 以原始 JSON、日志和固定目标 Manifest 为事实层，以专项 baseline 报告和最终状态文档为解释层，再由 README、交付指南和小学期工作报告引用同一组数字。删除仅作用于过程文档，不触碰源代码、原始设计和实验工件。

**Tech Stack:** Markdown、JSON、Python 3、pytest、PowerShell、Docker。

## Global Constraints

- 不修改 `E:\Semester6\小学期\系统设计.md`。
- Sandyaa 记为兼容性失败和 N/A，不使用模拟器结果。
- 不把候选 Finding 数量写成确认漏洞数量。
- 不生成未经真值标注支持的 Precision、Recall 或 F1。
- 只比较相同的 Django、Express、Gogs 六目标。

---

### Task 1: 固化事实数据

**Files:**
- Read: `reports/p0-acceptance/acceptance-summary.json`
- Read: `reports/api/campaigns/deep5-20260716-135012-a307b4/batch-report.json`
- Read: `experiments/results/baselines/deepaudit-v4pro/20260717-011207-v4pro-baseline6-r1/baseline-summary.json`
- Read: `experiments/results/baselines/sandyaa-official/20260717-011207-v4pro-baseline6-r1/*/run-result.json`
- Create: `experiments/results/baselines/20260717-011207-v4pro-baseline6-r1-analysis.json`

- [ ] 解析各事实源并验证目标数、状态、候选数、费用、耗时和退出码。
- [ ] 按目标 CVE 行为和修复版负对照执行保守匹配。
- [ ] 写入机器可读分析 JSON，保留每个结论的证据路径和限制。
- [ ] 重新读取分析 JSON，确认数字可复算且没有缺失目标。

### Task 2: 生成正式 baseline 技术报告

**Files:**
- Create: `docs/baseline-experiment-report.md`
- Modify: `experiments/results/baselines/20260717-011207-v4pro-baseline6-r1-comparison-manifest.md`

- [ ] 写技术摘要，先给出可比较性结论。
- [ ] 补齐目标级表和项目对级表。
- [ ] 区分候选数、自身 verified、目标 CVE 命中和修复版同漏洞误报。
- [ ] 记录 Sandyaa 的兼容性失败、退出码、阶段和耗时。
- [ ] 明示不能据此计算正式 Precision、Recall 和 F1。

### Task 3: 更新仓库权威文档

**Files:**
- Modify: `README.md`
- Modify: `docs/current-status.md`
- Modify: `docs/evaluation.md`
- Modify: `docs/llm.md`
- Modify: `docs/presentation-reference.md`
- Modify: `docs/system-delivery-guide.md`

- [ ] 将十目标最终结果、P0、Docker 和测试证据写入状态文档。
- [ ] 将 baseline 方法和结果写入 evaluation 与交付指南。
- [ ] 将 Sandyaa/DeepSeek 兼容性边界写入 LLM 文档。
- [ ] 更新 PPT 页内容、演示口径和答辩边界。
- [ ] 更新 README 状态摘要与导航。

### Task 4: 生成小学期最终交付文档

**Files:**
- Create: `E:\Semester6\小学期\工作报告.md`
- Create: `E:\Semester6\小学期\项目现状与验收说明.md`
- Create: `E:\Semester6\小学期\配置情况文档.md`
- Preserve: `E:\Semester6\小学期\系统设计.md`

- [ ] 在仓库暂存目录使用补丁生成三个文档。
- [ ] 将暂存文件复制到小学期目录。
- [ ] 核对三个文档的标题、架构、工作流、矩阵、实验和限制完整。
- [ ] 比较 `系统设计.md` 修改前后 SHA-256。

### Task 5: 清除已确认的过程稿

**Files:**
- Delete: `E:\Semester6\小学期\1.md`
- Delete: `E:\Semester6\小学期\deepaudit.md`
- Delete: `E:\Semester6\小学期\handoff.md`
- Delete: `E:\Semester6\小学期\OpenCode-DeepAudit-Sandyaa-V4Pro六目标并行重跑指南.md`
- Delete: `docs/baseline-startup-guide.md`
- Delete: `docs/superpowers/plans/2026-07-17-deepaudit-sandyaa-v4pro-baseline6.md`

- [ ] 逐一确认删除对象的绝对路径位于允许范围。
- [ ] 删除文件，不删除 ZIP、PDF、附件或任何实验目录。
- [ ] 搜索仓库与小学期文档，移除指向已删除文件的链接。

### Task 6: 最终验证

**Files:**
- Verify: all modified documentation and experiment summaries

- [ ] 运行 JSON 解析与汇总数字一致性检查。
- [ ] 搜索 `TBD`、`TODO`、旧状态、错误模型名和不当结论。
- [ ] 检查 Markdown 相对链接。
- [ ] 运行 `python -m pytest tests -q`。
- [ ] 输出最终变更清单、保留限制和可点击交付路径。
