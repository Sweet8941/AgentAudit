# AgentAudit-LookSec LLM 接入与多智能体配置

> 本文说明后端 LLM profile、Auditor/Critic/Judge 角色路由、预算和密钥安全。  
> LLM 默认关闭。API Key 只允许保存在本机 `.env` 或进程环境变量中，前端不录入、不保存、也不返回真实密钥。

## 1. LLM 在系统中的位置

系统中的大部分阶段是确定性代码：

- 仓库解析；
- 规则和外部工具扫描；
- 过滤、去重和 Triage；
- Evidence Graph；
- 调度和状态机；
- 安全验证；
- Docker 生命周期；
- Oracle；
- 报告。

LLM 只负责候选 Finding 的争议复核和证据摘要。它不能直接：

- 执行 shell；
- 操作 Docker；
- 对任意网络目标发起利用；
- 修改 `Verified` 判据；
- 绕过预算和 Top-N；
- 把语言判断当成真实漏洞。

关闭 LLM 时，系统使用 `HeuristicReviewAgent`，仍能完成完整非付费审计流程。

## 2. 配置来源

项目启动时由 `config.load_env_file()` 加载根目录 `.env`。不要提交真实 `.env`。

通用开关：

```env
AGENTAUDIT_LLM_ENABLED=false
AGENTAUDIT_LLM_PROFILE=deepseek
```

CLI 或 Web 创建任务时仍需显式启用 LLM。环境变量表示“配置允许使用”，任务参数表示“本次任务选择使用”。

## 3. 前端配置边界

Web 前端采用“后端预配置、前端选择”的方式：

- API Key、Base URL 和敏感凭据由管理员或本机用户写入 `.env`；
- 前端可以选择已经支持的 profile；
- 前端可以显示模型名称和配置是否就绪；
- 前端不显示真实 API Key；
- 前端不把 API Key 写入请求、任务状态、事件或报告；
- 持久化批次只允许使用系统认可的固定 profile 和预算边界。

如果工具与模型页面显示 `missing`，应在后端 `.env` 中配置并重启 API，而不是在浏览器中输入密钥。

## 4. 支持的 Profile

### 4.1 DeepSeek 官方 API

```env
AGENTAUDIT_LLM_ENABLED=true
AGENTAUDIT_LLM_PROFILE=deepseek

DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_API_KEY=填写本机密钥
DEEPSEEK_MODEL=deepseek-v4-pro
DEEPSEEK_TIMEOUT_SECONDS=120
DEEPSEEK_MAX_TOKENS=1600
DEEPSEEK_TEMPERATURE=0.1
DEEPSEEK_ENABLE_THINKING=false
```

DeepSeek profile 通过 OpenAI-compatible Chat Completions 调用。模型名称应以当前账号实际可用值为准。

如果启用 Thinking：

```env
DEEPSEEK_ENABLE_THINKING=true
DEEPSEEK_THINKING_BUDGET=1024
```

Thinking 会增加延迟、输出和费用，只应在复杂复核中开启。

### 4.2 讯飞星辰 Coding Plan

讯飞 Coding Plan 与按 Token 计费接口的 Base URL 可能不同。当前配置示例：

```env
AGENTAUDIT_LLM_ENABLED=true
AGENTAUDIT_LLM_PROFILE=xfyun

XFYUN_BASE_URL=https://maas-coding-api.cn-huabei-1.xf-yun.com/v2
XFYUN_API_KEY=填写讯飞 Coding Plan APIKey
XFYUN_MODEL=astron-code-latest
XFYUN_TIMEOUT_SECONDS=120
XFYUN_MAX_TOKENS=2000
XFYUN_TEMPERATURE=0.1
```

不要把 Coding Plan 的 Key 配到不匹配的 Token API endpoint。

### 4.3 SiliconFlow

```env
AGENTAUDIT_LLM_ENABLED=true
AGENTAUDIT_LLM_PROFILE=siliconflow

SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1
SILICONFLOW_API_KEY=填写本机密钥
SILICONFLOW_MODEL=Qwen/Qwen3.5-397B-A17B
SILICONFLOW_TIMEOUT_SECONDS=120
SILICONFLOW_MAX_TOKENS=1600
SILICONFLOW_TEMPERATURE=0.1
```

模型标识必须与 SiliconFlow 当前账户支持的模型一致。

### 4.4 通用 OpenAI-compatible

当 profile 不是内置名称时，系统读取通用变量：

```env
AGENTAUDIT_LLM_ENABLED=true
AGENTAUDIT_LLM_PROFILE=custom
AGENTAUDIT_LLM_PROVIDER=openai-compatible
AGENTAUDIT_LLM_BASE_URL=https://example.com/v1
AGENTAUDIT_LLM_API_KEY=填写本机密钥
AGENTAUDIT_LLM_MODEL=example-model
AGENTAUDIT_LLM_TIMEOUT_SECONDS=120
AGENTAUDIT_LLM_MAX_TOKENS=1600
AGENTAUDIT_LLM_TEMPERATURE=0.1
```

客户端会在 Base URL 后解析 Chat Completions 路径。自定义服务需要兼容：

- Bearer Token；
- `model`；
- `messages`；
- JSON 响应中的 choices/content；
- 可选 usage。

## 5. Auditor、Critic、Judge

### 5.1 角色职责

| 角色 | 输入 | 主要输出 |
| --- | --- | --- |
| Auditor | Finding、代码、工具和仓库上下文 | 风险判断、证据、缺口、置信度 |
| Critic | Finding、Auditor 结论和反驳上下文 | 误报、不可达、防护和反证 |
| Judge | Finding、Auditor、Critic 和证据摘要 | 最终复核建议 |

三个角色都输出结构化 Review，不直接输出 `Verified`。

### 5.2 角色级 Profile

```env
AGENTAUDIT_LLM_AUDITOR_PROFILE=xfyun
AGENTAUDIT_LLM_AUDITOR_MODEL=astron-code-latest
AGENTAUDIT_LLM_AUDITOR_MAX_TOKENS=2400

AGENTAUDIT_LLM_CRITIC_PROFILE=deepseek
AGENTAUDIT_LLM_CRITIC_MODEL=deepseek-v4-pro
AGENTAUDIT_LLM_CRITIC_MAX_TOKENS=1500

AGENTAUDIT_LLM_JUDGE_PROFILE=deepseek
AGENTAUDIT_LLM_JUDGE_MODEL=deepseek-v4-pro
AGENTAUDIT_LLM_JUDGE_MAX_TOKENS=1200
AGENTAUDIT_LLM_JUDGE_ENABLE_THINKING=false
```

角色还支持：

```text
AGENTAUDIT_LLM_<ROLE>_PROVIDER
AGENTAUDIT_LLM_<ROLE>_BASE_URL
AGENTAUDIT_LLM_<ROLE>_API_KEY
AGENTAUDIT_LLM_<ROLE>_MODEL
AGENTAUDIT_LLM_<ROLE>_TIMEOUT_SECONDS
AGENTAUDIT_LLM_<ROLE>_MAX_TOKENS
AGENTAUDIT_LLM_<ROLE>_TEMPERATURE
AGENTAUDIT_LLM_<ROLE>_ENABLE_THINKING
AGENTAUDIT_LLM_<ROLE>_THINKING_BUDGET
```

`<ROLE>` 为 `AUDITOR`、`CRITIC` 或 `JUDGE`。

### 5.3 配置优先级

角色配置优先级：

1. 角色级显式 Base URL/API Key/Model；
2. 角色级 profile；
3. 任务的 `--llm-profile` fallback；
4. `AGENTAUDIT_LLM_PROFILE`；
5. 内置 profile 默认值。

因此，CLI 传入 `--llm-profile deepseek` 不一定覆盖已经配置的角色 profile。若希望三个角色临时统一，应同时修改三个角色配置或在专用批次逻辑中显式强制统一路由。

## 6. Top-N 与轮数

### 6.1 Top-N

`--llm-top-n` 限制进入真实 LLM 的 Finding 数量。全量 Finding 仍会接受启发式复核、过滤和证据建图。

选择依据包含：

- 严重度；
- Triage；
- 工具来源；
- 代码证据；
- 类别；
- 现有置信度。

建议：

| 场景 | Top-N |
| --- | ---: |
| 配置冒烟 | 1 |
| 小项目 | 3–10 |
| 常规项目 | 5–20 |
| 批量实验 | 每目标固定较小值 |

### 6.2 轮数

`--llm-rounds 1` 仍通常包含 Auditor、Critic、Judge 三次角色调用。更高轮数表示在首轮三角色后执行额外协作周期，不是“只调用一次模型”。

批量任务必须限制 Top-N 和轮数，否则调用次数会随目标数和 Finding 数放大。

## 7. 预算系统

### 7.1 软硬上限

- Soft limit：达到后应减少或停止新的付费动作，但允许安全收尾；
- Hard limit：禁止新的付费调用。

CLI：

```text
--budget-soft
--budget-hard
--budget-ledger
```

示例：

```powershell
.\.venv\Scripts\agentaudit.exe scan .\examples\vulnerable-python `
  --out .\reports\llm-demo `
  --scanner rules `
  --llm `
  --llm-rounds 1 `
  --llm-top-n 1 `
  --budget-soft 1 `
  --budget-hard 2 `
  --budget-ledger .\reports\llm-campaign-usage.jsonl
```

### 7.2 共享账本

`LLMBudgetLedger` 将每次调用写入 JSONL，记录：

- 时间；
- role/profile；
- model；
- 输入 token；
- 输出 token；
- 内部估算费用。

启动时会加载已有账本，因此恢复任务不会把已消费预算清零。

### 7.3 内部费用与服务商账单

系统费用是根据模型价格配置和 usage 计算的内部账本，不等于服务商侧冻结额度或最终发票。正式报告应说明：

- 内部估算口径；
- 软硬预算；
- 服务商实际账单可能存在差异。

## 8. 配置检查

只检查配置，不发送真实请求：

```powershell
.\.venv\Scripts\agentaudit.exe llm-check --no-request --profile deepseek
.\.venv\Scripts\agentaudit.exe llm-check --no-request --profile xfyun
.\.venv\Scripts\agentaudit.exe llm-check --no-request --profile siliconflow
```

允许一次真实请求：

```powershell
.\.venv\Scripts\agentaudit.exe llm-check --profile deepseek
```

正式批次前应先执行 Top-N=1、低预算单项目冒烟。

## 9. 常见问题

### 9.1 前端显示未就绪

原因通常是：

- `.env` 未加载；
- Key 为空；
- Base URL 错误；
- 模型为空；
- API 服务未在修改环境后重启。

前端只显示 `configured/missing` 等脱敏状态。

### 9.2 返回 401/403

检查：

- API Key 是否属于对应 endpoint；
- Coding Plan 与 Token Plan 是否混用；
- Bearer Token 格式；
- 账户权限和模型权限。

### 9.3 返回模型不存在

模型名称由服务商决定。修改 profile 的 `*_MODEL`，不要修改代码中的审计角色逻辑。

### 9.4 JSON 解析失败

LLM 提示要求结构化 JSON，但模型仍可能输出 Markdown 或额外文字。`agents/review.py` 会尝试提取 JSON 对象；持续失败时应：

- 降低温度；
- 使用更稳定模型；
- 减少输出长度；
- 检查代理服务是否修改响应。

### 9.5 没有调用

检查：

- 任务是否启用 LLM；
- 是否有 Finding 进入 Top-N；
- 配置是否 ready；
- Hard limit 是否达到；
- 是否使用了仅启发式模式；
- `llm-usage.jsonl` 和事件。

## 10. 密钥与日志安全

必须遵守：

- `.env` 在 `.gitignore` 中；
- 不把真实 Key 写入 README、测试、脚本、manifest 和报告；
- 不把 Key 作为前端请求字段；
- 工具状态只返回 `configured` 或 `missing`；
- 异常消息不得拼接 Authorization Header；
- 验证脚本对 Secret 样本进行掩码；
- 分享报告前检查原始工具输出是否包含真实凭据；
- 怀疑泄露时立即撤销并轮换密钥。

## 11. 推荐配置策略

### 日常无付费扫描

```env
AGENTAUDIT_LLM_ENABLED=false
```

任务不勾选 LLM，使用规则、工具、RAG 和启发式复核。

### 小规模多智能体复核

- Top-N 1–5；
- 一轮；
- Soft 1–2 CNY；
- Hard 2–3 CNY；
- 先单项目冒烟。

### 正式多目标批次

- 固定目标版本；
- 固定统一 profile 或公开角色路由；
- 共享账本；
- 每目标固定 Top-N 和轮数；
- 统一软硬预算；
- 允许持久化恢复；
- 最终报告同时披露模型、角色、调用数、Token 和内部费用。

## 12. 2026-07-17 最终实测配置与兼容性

正式十目标 Campaign `deep5-20260716-135012-a307b4` 已统一使用 DeepSeek 官方 API：

| 角色 | 服务商 | 模型 | 调用 | 内部费用 |
| --- | --- | --- | ---: | ---: |
| Auditor | DeepSeek official | `deepseek-v4-pro` | 78 | ¥0.3285 |
| Critic | DeepSeek official | `deepseek-v4-pro` | 219 | ¥2.2032 |
| Judge | DeepSeek official | `deepseek-v4-pro` | 202 | ¥2.2906 |
| 合计 | DeepSeek official | `deepseek-v4-pro` | 499 | ¥4.8223 |

输入 1,088,852 tokens，输出 259,385 tokens；共享软上限 ¥40、硬上限 ¥50，均未触发。费用为 AgentAudit 内部价表估算，不代替 DeepSeek 控制台账单。

早期 LLM-20 不是全 DeepSeek：Auditor 使用讯飞 `astron-code-latest`，Critic 使用 `deepseek-v4-flash`，Judge 使用 `deepseek-v4-pro`。文档、PPT 和比较表必须按运行批次分别披露，不能把早期 306 次调用改写成统一 DeepSeek V4 Pro。

Sandyaa 官方 CLI 使用 DeepSeek 官方 Anthropic-compatible `deepseek-v4-pro[1m]` 时，六目标全部 exit code 1。端点返回 Markdown 自然语言，而 Sandyaa 的 ContextAnalyzer/策略分析期望结构化 JSON。这个事实只支持“当前组合兼容性失败”，不支持“DeepSeek API 不可用”或“Sandyaa 检测能力为零”。实验协议禁止用模拟器替代正式结果。
