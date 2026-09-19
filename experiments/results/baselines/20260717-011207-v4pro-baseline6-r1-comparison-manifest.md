# Baseline 6 Comparison Manifest

- Run ID：`20260717-011207-v4pro-baseline6-r1`
- 固定目标：Django 4.0.3/4.0.4、Express 4.19.1/4.19.2、Gogs 0.13.3/0.13.4
- AgentAudit-LookSec：十目标正式 Campaign 中的相同六目标
- DeepAudit：DeepSeek 官方 `deepseek-v4-pro`
- Sandyaa：DeepSeek 官方 Anthropic-compatible `deepseek-v4-pro[1m]`
- Accuracy 规则：候选数量不是 Precision、Recall 或 F1

## Target-Level Table

| System | Target | Status | Duration (s) | Candidates | Internal verified | Target CVE result |
| --- | --- | --- | ---: | ---: | ---: | --- |
| AgentAudit-LookSec | Django 4.0.3 vulnerable | completed | 1,135 | 837 | 0 | miss |
| DeepAudit | Django 4.0.3 vulnerable | completed | 1,577 | 18 | 1 | miss |
| Sandyaa | Django 4.0.3 vulnerable | exit 1 | 38 | N/A | N/A | N/A |
| AgentAudit-LookSec | Django 4.0.4 patched | completed | 1,137 | 835 | 0 | no same-CVE claim |
| DeepAudit | Django 4.0.4 patched | completed | 651 | 19 | 0 | no same-CVE claim |
| Sandyaa | Django 4.0.4 patched | exit 1 | 23 | N/A | N/A | N/A |
| AgentAudit-LookSec | Express 4.19.1 vulnerable | completed | 370 | 6 | 0 | miss |
| DeepAudit | Express 4.19.1 vulnerable | completed | 1,098 | 10 | 6 | **hit CVE-2024-29041** |
| Sandyaa | Express 4.19.1 vulnerable | exit 1 | 20 | N/A | N/A | N/A |
| AgentAudit-LookSec | Express 4.19.2 patched | completed | 498 | 6 | 0 | no same-CVE claim |
| DeepAudit | Express 4.19.2 patched | completed | 811 | 20 | 2 | no same-CVE claim |
| Sandyaa | Express 4.19.2 patched | exit 1 | 9,331 | N/A | N/A | N/A |
| AgentAudit-LookSec | Gogs 0.13.3 vulnerable | completed | 2,522 | 94 | 0 | miss |
| DeepAudit | Gogs 0.13.3 vulnerable | completed | 660 | 16 | 0 | miss |
| Sandyaa | Gogs 0.13.3 vulnerable | exit 1 | 20 | N/A | N/A | N/A |
| AgentAudit-LookSec | Gogs 0.13.4 patched | completed | 2,435 | 179 | 0 | no same-CVE claim |
| DeepAudit | Gogs 0.13.4 patched | completed | 835 | 24 | 0 | no same-CVE claim |
| Sandyaa | Gogs 0.13.4 patched | exit 1 | 16 | N/A | N/A | N/A |

## Pair-Level Summary

| System | Completed | Target CVE hits / 3 | Patched same-CVE false positives / 3 | Target-CVE hit rate | Accuracy status |
| --- | ---: | ---: | ---: | ---: | --- |
| AgentAudit-LookSec | 6/6 | 0/3 | 0/3 | 0.0% | limited target-CVE observation |
| DeepAudit | 6/6 | 1/3 | 0/3 | 33.3% | limited target-CVE observation |
| Sandyaa official | 0/6 | N/A | N/A | N/A | compatibility-failed |

## Sandyaa Compatibility Failure

- 六个目标均为 exit code 1。
- Express 修复版运行 9,331 秒后在 ContextAnalyzer 阶段失败。
- 其余五个目标在 16–38 秒内失败。
- 根因是端点返回 Markdown 自然语言，而 Sandyaa 期望结构化 JSON。
- `formal_emulator_substitution=forbidden`，模拟器输出不进入正式比较。

## Matching Rules

1. 只有目标行为和文件/函数/数据流证据相符时才计目标 CVE 命中。
2. 泛化的同类别风险不计目标 CVE 命中。
3. 修复版只有再次声明同一行为或漏洞链时才计同 CVE 误报。
4. Sandyaa 失败运行不计算检测指标。
5. Precision、Recall 和 F1 只在所有纳入 Finding 获得独立真值标签后计算。

完整解释见 `docs/baseline-experiment-report.md`，机器可读结果见 `20260717-011207-v4pro-baseline6-r1-analysis.json`。
