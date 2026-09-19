# LLM-20 正式批次验收摘要

- 运行时间：2026-07-16 11:30:14 至 13:09:55（约 1 小时 39 分 41 秒）
- 固定清单：`targets/evaluation-historical-20.json`
- 运行模式：`research`，Rules + Semgrep + Gitleaks，LLM Top-3，Beam/MCTS 条件搜索
- 共享预算：软上限 40 CNY，硬上限 40 CNY；实际内部计费 1.3318 CNY，未触发软/硬上限
- 项目结果：20/20 扫描完成，0 跳过，0 失败
- 扫描器结果：Rules 20/20、Semgrep 20/20、Gitleaks 20/20 均为 completed
- 报告工件：20/20 均生成 JSON、Markdown、HTML、PDF，且 20 份 JSON 均可解析
- 安全发现：5,594 项；Critical 265、High 1,173、Medium 4,074、Low 82
- 证据图：5,594 张；成本感知迭代 299 次；Beam/MCTS 搜索 52 次
- LLM 调用：306 次；输入 523,718 tokens，输出 133,854 tokens
- Auditor：讯飞 `astron-code-latest`，103 次，内部计费 0 CNY
- Critic：DeepSeek 官方 `deepseek-v4-flash`，102 次，内部计费 0.2752 CNY
- Judge：DeepSeek 官方 `deepseek-v4-pro`，101 次，内部计费 1.0566 CNY
- 每个项目均发生真实 LLM 调用，最少 9 次；不是“仅带 `--llm` 参数但实际零调用”的批次

主要工件：

- `batch-report.json`：机器可读总报告
- `batch-report.md`：Markdown 总报告
- `batch-report.html`：前端可查看总报告
- `llm-campaign-usage.jsonl`：逐次 LLM Token 与内部费用账本
- `targets/<project>/`：每项目独立报告、事件、工具工件、检查点与验证材料

## 结论边界

本批证明 20 个固定历史版本能够通过统一多智能体审计流完成扫描、证据构建、三角色 LLM 复核、条件搜索和报告生成。清单中的 `baseline_eligibility` 仍为 `pending-advisory-and-patched-control` 或排除状态，因此本批不能单独用于宣称 CVE 精确率、召回率、F1 或 5,594 项发现均为真实漏洞。正式准确率对比仍需为代表性项目补齐已验证漏洞版本和修复后负对照。

40 CNY 是系统根据模型名与 Token 价表计算的单进程共享内部上限，不是服务商侧账单冻结；本次实际费用远低于上限，且三个响应模型名均与内部价表精确匹配。
