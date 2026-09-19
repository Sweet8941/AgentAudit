# Deep-5 官方漏洞/修复版本对

> 更新日期：2026-07-16。本文记录用于深度扫描和 baseline 的固定源码边界。候选 finding 只有同时满足官方公告、受影响版本、修复边界和正负对照，才允许进入准确率统计。

## 1. 固定版本与提交

| 项目 | 真值 | 漏洞版本提交 | 修复版本提交 | 修复边界证据 |
| --- | --- | --- | --- | --- |
| Django | CVE-2022-28346，列别名 SQL 注入 | 4.0.3 `a3a5fbdf848bd76ab65d602ed88f41ea648de9cd` | 4.0.4 `89807fbde8b7b17d00434bc4695535855e96fe77` | 4.0.x 修复提交 `800828887a0509ad1162d6d407e94d8de7eafc60`，新增 `FORBIDDEN_ALIAS_PATTERN` 与回归测试 |
| Express | CVE-2024-29041，畸形 URL 开放重定向 | 4.19.1 `4f0f6cc67d531431c096ea006c2191b92931bbc3` | 4.19.2 `04bc62787be974874bc1467b23606c36bc9779ba` | 4.x 分支修复 `da4d763ff6ba9df6dbd8f1f0b1d05412dda934d5`；公告还列出 `0867302...` 与 `0b74695...` |
| Apache Struts | CVE-2024-53677，旧文件上传逻辑路径穿越/RCE | 6.3.0.2 `ad95ab30f284e919d6560cbc396926f43bf8d32b` | 6.4.0 `9c5c80d1731a13af0dc80fc3a04700f9a15dcf2a` | 新上传机制提交 `0bc0217b9de49545b8307a98d6ca2cce3a85390f`，6.4.0 引入 `ActionFileUploadInterceptor`/`UploadedFilesAware` |
| Gogs | CVE-2025-64111，符号链接绕过导致 `.git/config` 写入/RCE | 0.13.3 `5084b4a9b77a506f5e287e82e945e1c6882b827a` | 0.13.4 `d958a47a0e9d8747e399c687fdb3ec64a3b1a736` | 修复提交 `c3eca1fca3a4750e55dfa6d9935564a897232858`，检查整个路径层级的符号链接 |
| Apache HTTP Server | CVE-2021-41773/42013，路径规范化绕过 | 2.4.49 `bd351125ec14fa6bd47e2810141109b5754077a9` | 2.4.51 `275f2c2d7f32787eaf858b1acbb99de3616454b7` | Apache 官方公告明确 2.4.51 完整修复；本实验以 2.4.51 固定 tag 提交作为可复现修复边界 |

官方来源：

- Django：https://www.djangoproject.com/weblog/2022/apr/11/security-releases/
- Express：https://github.com/advisories/GHSA-rv95-896h-c2vc
- Struts：https://cwiki.apache.org/confluence/spaces/WW/pages/327979397/S2-067
- Gogs：https://github.com/advisories/GHSA-gg64-xxr9-qhjp
- Apache HTTP Server：https://httpd.apache.org/security/vulnerabilities_24.html

机器可读记录位于：

- `targets/evaluation-deep-5-pairs.json`
- `datasets/ground-truth/resolved-versions.json`

## 2. 源码准备

```powershell
cd E:\Code\semester6\AgentAudit\1\AgentAudit
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\prepare-deep5-pairs.ps1
```

脚本只从官方仓库创建固定 tag 的 detached worktree，随后核对实际 commit、tree SHA 和工作区清洁状态。扫描与 baseline 均应使用这些本地目录，不能临时扫描默认分支。

## 3. Docker 正负补丁 Oracle

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\verify-deep5-harnesses.ps1
```

2026-07-16 实际结果为 5/5 通过，证据位于 `reports/deep5-harness/20260716-final/`。每一组均在 `python:3.12-slim` 临时容器中执行，并使用：

- `--network none`
- `--read-only`
- `--cap-drop ALL`
- `no-new-privileges`
- 漏洞版与修复版源码只读挂载
- `--rm` 自动清理，并再次检查无同名残留容器

这里的 Oracle 证明的是“源码确实跨越官方安全补丁边界”，不能写成“已成功远程利用五个项目”。网络级漏洞确认仍要求项目专用服务、baseline/attack 差分和修复后负对照。

## 4. 增强深扫入口

先执行不付费预检：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\run-deep5-pairs.ps1 -PreflightOnly
```

正式深扫：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\run-deep5-pairs.ps1 `
  -SoftBudgetCny 16 -HardBudgetCny 20 -ConfirmPaidRun
```

该批次对 10 个固定目标使用相同参数：Research 模式、Rules/Semgrep/Gitleaks、语言工具、CodeQL、Joern、启发式复核、验证工件、MCTS、Top-5、3 轮 Auditor/Critic/Judge 和共享费用账本。CodeQL 以整仓为目标；Joern 超过安全文件上限时必须在报告中显示 `skipped`，不得写成已完成整仓 CPG。

## 5. 正式指标门槛

每个项目至少存在一个已知漏洞真值，但这不意味着项目内所有其他候选都已被人工标注。因此：

- 已知 CVE 是否被命中可计算五项 `CVE hit rate`；
- Precision 必须先逐项确认所有被计入的 finding 是真阳性还是误报；
- Recall 的分母只能使用已完成治理的真值集合；
- 修复版仍命中同一漏洞，应计为负对照误报；
- 补丁 Oracle 不能替代漏洞运行时 Oracle。

## 6. 2026-07-17 最终实验状态

- Docker 补丁边界 Harness：5/5 passed，证据位于 `reports/deep5-harness/20260716-final/`；
- AgentAudit-LookSec 十目标 Campaign：10/10 completed、0 failed；
- 六目标 baseline：Django、Express、Gogs 的漏洞/修复版本对已完成归一化；
- DeepAudit：6/6 completed，按目标行为与源码证据命中 Express CVE-2024-29041，目标 CVE 命中为 1/3；
- AgentAudit-LookSec 相同六目标：6/6 completed，三个目标 CVE 均未形成可计分命中；
- Sandyaa official：0/6，因 DeepSeek Anthropic-compatible 响应格式不符合其结构化 JSON 预期而记为 compatibility-failed，检测指标为 N/A。

上述 1/3 和 0/3 只表示三个固定目标 CVE 的小样本命中观察，不是完整 Recall。完整方法见 `docs/baseline-experiment-report.md`。
