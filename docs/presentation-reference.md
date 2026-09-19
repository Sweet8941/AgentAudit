# AgentAudit-LookSec 汇报 PPT 内容与讲稿参考

> 本文用于课程汇报、系统演示和答辩。  
> 系统架构、功能和边界可以直接使用；正式十目标实验结果尚未完成，相关页面只保留结构，不填写中途数字。

## 1. 汇报主线

建议围绕一个问题展开：

> 如何把“扫描器产生的候选风险”转化为“具有代码、工具、知识、Agent 和运行证据的可复核安全结论”？

主线：

1. 单工具结果噪声大且语义分散；
2. AgentAudit 先统一仓库和 Finding 模型；
3. 再用 Evidence Graph 明确需要证明的问题；
4. 使用成本感知调度决定下一步证据动作；
5. LLM 多智能体负责争议复核，不负责强验证；
6. Docker 和专属 Oracle 提供可复现运行证据；
7. 持久化批次使长时间正式扫描可以观察、暂停和恢复；
8. 最终输出证据链、报告、费用和限制，而不仅是漏洞列表。

## 2. 推荐页数

主体建议 16 页：

| 页 | 主题 |
| ---: | --- |
| 1 | 封面 |
| 2 | 背景与问题 |
| 3 | 系统目标和设计原则 |
| 4 | 整体架构 |
| 5 | 端到端审计流程 |
| 6 | 创新一：证据义务图 |
| 7 | 创新二：成本感知补证 |
| 8 | 创新三：有限深度搜索 |
| 9 | 多智能体协同 |
| 10 | 程序理解与工具集 |
| 11 | Docker 与强验证 |
| 12 | Web、任务和持久化批次 |
| 13 | 报告、状态和费用 |
| 14 | 系统已实现与已验收能力 |
| 15 | 正式实验设计与当前状态 |
| 16 | 总结与边界 |

答辩时间较短时，可合并 7/8、10/11、13/14。

## 3. 逐页内容

### 第 1 页：封面

标题：

> AgentAudit-LookSec：证据驱动的多工具、多智能体开源项目安全审计系统

副标题可写：

> 从候选 Finding 到可复核结论、运行证据与持久化报告

页面信息：

- 姓名；
- 学号；
- 课程；
- 指导教师；
- 日期。

讲稿：

> 本项目不是单个扫描器，而是一个安全审计编排系统。它负责理解项目、运行工具、治理候选结果、建立证据义务、进行多智能体复核，并在安全边界内执行 Docker 运行验证，最终输出可追踪报告。

### 第 2 页：背景与问题

建议用四个问题框：

1. 多个工具输出格式和严重度不一致；
2. 扫描命中包含误报、测试代码和不可达路径；
3. LLM 能解释代码，但不能代替确定性漏洞验证；
4. 深度项目扫描时间长，普通请求或终端中断后难以继续。

讲稿：

> 传统扫描流程往往把工具结果直接当成漏洞列表。实际审计需要回答输入是否可控、危险路径是否可达、是否存在防护、运行时是否真的产生安全影响。另一方面，长时间多项目扫描还需要状态、费用、恢复和工件管理。

### 第 3 页：目标与设计原则

目标：

- 统一 Finding；
- 多语言仓库理解；
- 多工具编排；
- 证据而非单一置信度；
- 可选 LLM；
- 可复现强验证；
- 长任务可恢复；
- 多格式交付。

原则：

```text
Candidate ≠ Vulnerability
LLM Opinion ≠ Verified
Reachable ≠ Exploitable
Tool Adapter ≠ Successful Execution
```

讲稿：

> 系统从一开始就区分候选、复核、可达、尝试和强验证状态。任何工具或模型都不能单独越过证据边界。

### 第 4 页：整体架构

建议使用：

```mermaid
flowchart TB
    U["Web / CLI / API"] --> R["Repository Profile"]
    R --> O["Orchestrator"]
    O --> S["Rules / SAST / SCA / Secrets / CPG"]
    S --> F["Filter / Dedup / Triage"]
    F --> E["Evidence Graph / Ledger"]
    E <--> K["CWE / OWASP / CVE / Memory"]
    E <--> A["Auditor / Critic / Judge"]
    E <--> C["Cost-aware Loop / Beam / MCTS"]
    C --> V["Safe Validation / Docker / Oracle"]
    E --> P["JSON / HTML / PDF / SARIF"]
    V --> P
    P --> W["Tasks / Campaigns / Reports"]
```

讲稿重点：

- Orchestrator 是中心；
- 工具和 Agent 都产生证据；
- Docker 是隔离域；
- 报告和状态是同一数据链的输出。

### 第 5 页：端到端审计流程

建议展示十阶段：

```text
1. 导入目标
2. 仓库画像
3. 多工具发现
4. 过滤、去重、Triage
5. 启发式与可选 LLM 复核
6. Evidence Graph
7. 成本感知补证
8. Safe Validation
9. Runtime / Exploit / Oracle
10. 报告、存储与记忆
```

讲稿：

> 系统先低成本理解和扫描，再逐步把资源投入高风险、证据缺口大的候选。不是每条 Finding 都进入 LLM 或 Docker。

### 第 6 页：创新一——证据义务图

页面内容：

- Finding 只提供线索；
- Evidence Graph 把判断拆成具体问题；
- Ledger 保存支持、反驳和未知证据；
- 最终决策能够追溯到证据来源。

示例：

```mermaid
flowchart LR
    F["SQL Injection Finding"] --> S["输入是否可控"]
    F --> P["是否传播到 SQL"]
    F --> Q["是否参数化"]
    F --> R["入口是否可达"]
    F --> O["运行 Oracle"]
    S --> D["Decision"]
    P --> D
    Q --> D
    R --> D
    O --> D
```

讲稿：

> 与一个总置信度相比，证据义务图能明确“还缺什么”和“为什么停止”。它也允许反驳证据进入同一结构。

### 第 7 页：创新二——成本感知补证

页面内容：

| 动作 | 成本 | 典型用途 |
| --- | ---: | --- |
| 代码上下文/AST | 低 | source/sink、附近防护 |
| 依赖/Secret/RAG | 低到中 | 版本、知识和历史 |
| CodeQL/Joern | 中到高 | 跨文件数据流和 CPG |
| LLM | 付费 | 争议复核 |
| Runtime/Docker | 高 | 可达和运行影响 |

讲稿：

> Scheduler 不是固定地把所有能力全部运行，而是根据证据缺口、风险和预算选择下一步。Top-N、迭代数和预算共同控制成本。

### 第 8 页：创新三——有限深度搜索

页面内容：

- Beam：保留若干最有价值路径；
- MCTS：选择、展开、评估、回传；
- 搜索对象是“补证动作”，不是攻击 payload；
- 输出路径、reward、覆盖率和停止原因。

讲稿：

> 对复杂候选，下一步可能选择代码分析、知识检索、Agent 复核或运行验证。搜索用于在有限资源下探索这些动作组合，并严格限制深度和候选数。

### 第 9 页：多智能体协同

建议图：

```mermaid
sequenceDiagram
    participant O as Orchestrator
    participant A as Auditor
    participant C as Critic
    participant J as Judge
    participant E as Evidence Ledger

    O->>A: Finding + code + tool evidence
    A-->>E: risk argument
    O->>C: Finding + Auditor output
    C-->>E: counter-evidence
    O->>J: complete dispute context
    J-->>E: final review recommendation
```

强调：

- 三个角色可使用不同模型；
- 启发式覆盖全量；
- LLM 只处理 Top-N；
- Judge 不产生 `Verified`；
- API Key 只在后端环境。

### 第 10 页：程序理解与工具集

左侧展示内部能力：

- 语言、依赖、框架；
- 入口和符号；
- Python AST；
- Tree-sitter；
- 轻量数据流；
- Runtime 检测。

右侧展示外部工具类别：

- SAST：Semgrep、Bandit、CodeQL、Joern、Gosec；
- Secrets：Gitleaks、TruffleHog；
- SCA/SBOM：OSV、pip/npm/Composer、Trivy、Syft、Grype；
- Dynamic：Nuclei、Playwright。

讲稿：

> 工具统一输出 ScannerResult 和 Finding。报告明确区分适配器存在、本机可用和本次成功执行。

### 第 11 页：Docker 与自动利用

生命周期：

```text
detect
→ safety check
→ build
→ start
→ wait
→ baseline
→ attack
→ oracle
→ logs
→ cleanup
```

P0 Oracle：

| 类型 | 判据 |
| --- | --- |
| SQL 注入 | 严格结构化差分 |
| 命令注入 | 随机 Canary |
| 路径遍历 | 随机 Marker |

安全边界：

- 只允许回环地址；
- 只允许受管容器；
- 阻止 privileged/host/docker.sock 等；
- 完整保存日志和清理记录；
- 修复对照必须保持非 Verified。

### 第 12 页：Web、任务和持久化批次

页面分成三层：

1. 单项目任务；
2. 父批次；
3. 子目标。

展示内容：

- 当前目标；
- 当前阶段；
- 已完成/总目标；
- Scanner；
- Evidence；
- Auditor/Critic/Judge；
- MCTS；
- LLM 调用和费用；
- 暂停、恢复、预算上调；
- 已完成项目报告。

讲稿：

> Campaign Worker 独立于浏览器和 API 请求。状态使用原子 JSON 保存，事件使用 JSONL，API 重启后能够重新发现运行中的 Worker。

### 第 13 页：报告、状态和费用

报告格式：

- JSON：完整事实；
- HTML：交互查看；
- Markdown/PDF：交付；
- SARIF：CI；
- SQLite：查询；
- Batch Report：多目标汇总。

状态：

```text
Candidate
→ Likely / Rejected
→ Prepared
→ Reachable
→ Attempted
→ Verified
```

费用：

- 按角色和模型记录；
- JSONL 共享账本；
- Soft/Hard limit；
- 内部估算不等于服务商账单。

### 第 14 页：系统已实现与已验收能力

建议分三列：

已实现：

- 主审计链；
- 多工具；
- RAG；
- Multi-Agent；
- Evidence Loop；
- Campaign；
- 多格式报告。

已实测/验收：

- P0 三类受控 Oracle；
- Docker 正负对照和清理；
- 真实 LLM 审计链；
- CodeQL/Joern 受控运行；
- Web 持久化批次。

仍有限制：

- 通用自动利用；
- 多租户；
- 所有语言/项目 Runtime；
- Finding 级完整 Precision/Recall/F1；
- 已知 CVE 定向命中能力；
- 更多参考系统兼容性。

可在页脚写：P0 3/3 漏洞正例通过、3/3 安全对照保持非 Verified；全量回归 302 passed。

### 第 15 页：最终实验结果与 Baseline

建议使用“十目标运行证据 + 六目标公平比较”上下两部分。

十目标正式深扫：

- Campaign：`deep5-20260716-135012-a307b4`；
- 10/10 完成，0 失败；
- 3,012 个候选、3,012 张证据图、8,307 条证据台账；
- 257 次成本感知动作、16 次 MCTS；
- DeepSeek V4 Pro 调用 499 次，内部计费 ¥4.8223；
- CodeQL 10/10；Joern 6 完成、4 跳过；Semgrep 9 完成、1 失败。

六目标 baseline：

| 系统 | 完成 | 目标 CVE 命中 | 修复版同 CVE 误报 | 结论 |
| --- | ---: | ---: | ---: | --- |
| AgentAudit-LookSec | 6/6 | 0/3 | 0/3 | 工作流完整，定向命中需增强 |
| DeepAudit | 6/6 | 1/3 | 0/3 | 命中 Express CVE-2024-29041 |
| Sandyaa official | 0/6 | N/A | N/A | DeepSeek 返回格式兼容性失败 |

讲稿：

> 这一页不按候选数量排名。两个系统的 Finding 生成和去重口径不同，只有目标 CVE 行为和修复版负对照可进行当前小样本比较。结果表明我们的工程和创新链路完整运行，但这三个目标 CVE 没有被定向命中；DeepAudit 命中一个。Sandyaa 没有有效输出，所以只能记录兼容性失败，不能记为检测能力为零。

### 第 16 页：总结

建议四句话：

1. 统一多工具结果，而不是简单堆叠；
2. 使用证据义务和成本调度把候选变成可解释结论；
3. LLM 负责争议复核，Oracle 负责强验证；
4. 持久化批次使复杂长任务具备状态、费用和恢复能力。

结尾：

> AgentAudit-LookSec 的价值不在于声称发现最多漏洞，而在于把每个结论、证据、成本、工具状态和验证边界记录清楚。

## 4. 演示流程

推荐演示不运行高成本正式批次，而是使用已有任务或小项目：

1. 打开 Web 控制台；
2. 展示“新建审计”的目标、模式、扫描器、验证和 LLM 开关；
3. 展示持久化批次配置，强调固定 manifest 和后端密钥；
4. 打开运行中或已完成任务；
5. 展示实时事件；
6. 打开项目 HTML；
7. 展示 Scanner 状态；
8. 展示一条 Finding 的 Evidence Graph；
9. 展示 Review、Iteration、Search；
10. 展示 Runtime/Oracle 工件；
11. 展示批次报告和费用；
12. 回到“当前状态”说明边界。

演示前应准备已生成报告，避免现场运行 CodeQL、Joern、Docker 或付费 LLM。

## 5. 建议截图

| 截图 | 用途 |
| --- | --- |
| 新建审计 | 展示单目标入口 |
| Deep-5 批次配置 | 展示固定目标和预算 |
| 父批次列表 | 展示完成进度和当前目标 |
| 子目标列表 | 展示漏洞/修复对照 |
| 实时事件 | 展示关键节点 |
| LLM 角色状态 | 展示 Auditor/Critic/Judge |
| Evidence Graph | 展示创新一 |
| Iteration/MCTS | 展示创新二、三 |
| Runtime/Oracle | 展示强验证 |
| 报告格式 | 展示交付能力 |

截图中应遮挡：

- API Key；
- 用户目录中不必要的个人信息；
- 真实未公开目标路径；
- 可能包含 Secret 的原始工具输出。

## 6. 常见答辩问题

### 6.1 系统与多个扫描器脚本有什么区别？

答：

> 扫描器只是发现层。系统还统一仓库画像、Finding、过滤去重、证据义务、Agent 复核、成本调度、运行验证、状态恢复和报告。

### 6.2 LLM 是否会产生幻觉？

答：

> 会，因此 LLM 只作为 Review 证据。强验证由确定性代码、Docker 工件和专属 Oracle 决定。关闭 LLM 后系统仍可运行。

### 6.3 为什么需要 Auditor、Critic、Judge？

答：

> Auditor 提出风险论证，Critic 主动寻找误报和防护，Judge 只在完整争议上下文上给复核建议。三者比单轮直接结论更容易暴露证据缺口。

### 6.4 Evidence Graph 与调用图有什么区别？

答：

> 调用图描述程序调用关系；Evidence Graph 描述审计结论需要哪些证据、当前证据支持还是反驳，以及还缺什么。

### 6.5 为什么不是所有 Finding 都运行 LLM？

答：

> 费用和收益不成比例。系统先过滤去重和启发式分层，只把 Top-N 高风险候选交给 LLM。

### 6.6 MCTS 搜索什么？

答：

> 搜索下一步证据动作，例如 AST、RAG、LLM 或 Runtime，而不是生成攻击 payload。

### 6.7 HTTP 200 是否代表利用成功？

答：

> 不代表。可达性和漏洞利用是不同状态。只有专属 Oracle 通过且工件完整才是 Verified。

### 6.8 为什么使用 Docker CLI？

答：

> 当前实现直接调用 Docker CLI，便于保存真实命令、退出码和日志，并通过明确的受管标签和安全检查控制资源。

### 6.9 长时间任务为什么不依赖 Web 请求？

答：

> 持久化批次使用独立 Python Worker，状态和事件落盘。浏览器或 API 重启后可以重新发现和展示 Worker。

### 6.10 现在能否证明优于其他系统？

答：

> 不能证明全面优于。相同六目标 baseline 已完成到可复核程度：DeepAudit 命中 1/3 个目标 CVE，自研系统为 0/3，Sandyaa 因兼容性失败为 N/A。我们的可展示优势是证据义务图、成本感知路径、有限搜索、持久化任务和完整工件；已知 CVE 定向命中仍需增强。

## 7. 答辩用语

推荐：

- 候选风险；
- 证据支持/反驳；
- 复核建议；
- 受控运行验证；
- 专属 Oracle；
- 已实现/已测试/已实测/已验收；
- 正式批次已完成，结论按证据边界披露。

避免：

- 扫描到的都是真漏洞；
- AI 自动确认漏洞；
- 所有漏洞都能利用；
- 已得到完整 Precision/Recall/F1；
- 已全面超过参考系统；
- 零误报；
- 全自动无人值守适用于任意项目。

## 8. 最终截图与数据来源

PPT 中所有数字已经以以下文件为准：

1. `reports/p0-acceptance/acceptance-summary.json`；
2. `reports/api/campaigns/deep5-20260716-135012-a307b4/batch-report.json`；
3. `experiments/results/baselines/20260717-011207-v4pro-baseline6-r1-analysis.json`；
4. `docs/baseline-experiment-report.md`。

建议最终截图：十目标父批次 10/10、共享费用 ¥4.8223、一个项目报告的证据义务图、成本动作/MCTS、Scanner 状态矩阵、P0 Oracle 工件，以及六目标 baseline 表。不要使用已经过时的“进行中”页面或中途费用截图。
