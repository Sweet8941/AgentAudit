# AgentAudit-LookSec 系统交付与架构说明

> 文档用途：说明当前系统真实实现、运行方式、架构边界和维护方法。  
> 面向对象：课程答辩人员、系统使用者、开发维护者和安全审计复核人员。  
> 事实边界：以当前源代码、配置、测试和已保存工件为准；正在运行的十目标正式批次不在本文固定最终实验数字。

## 1. 系统概述

AgentAudit-LookSec 是一个证据驱动的开源项目安全审计系统。它不是单个漏洞扫描器，也不是把多个工具的输出简单拼接成报告，而是负责：

1. 获取并理解目标仓库；
2. 选择和运行内部、外部安全工具；
3. 将工具结果归一化为统一的数据对象；
4. 过滤、去重和分层候选风险；
5. 为每条候选建立需要证明或反驳的证据义务；
6. 使用 AST、数据流、RAG、Agent、CodeQL、Joern 或运行验证补齐证据；
7. 在安全边界内执行 Docker 探测和有限自动利用；
8. 保存工具状态、证据、费用、事件和复现工件；
9. 输出适合机器处理、人工审阅、CI 和答辩展示的多种报告。

系统采用“确定性编排为主、LLM 争议复核为辅、运行 Oracle 决定强验证”的设计。关闭 LLM 后，仓库解析、扫描、过滤、证据建图、启发式复核、安全验证和报告仍然能够运行。

## 2. 设计原则

### 2.1 候选不等于漏洞

扫描器命中首先生成 `Finding`。`Finding` 表示“需要进一步审计的风险线索”，不表示漏洞已经可利用。系统允许结果处于：

- Candidate：候选；
- Likely：证据较强但未完成运行确认；
- Rejected：被证据反驳或判定为噪声；
- Prepared：已生成验证方案；
- Reachable：目标或入口可达；
- Attempted：已经执行受控验证但 Oracle 未通过；
- Verified：专属 Oracle 通过且工件完整。

普通 HTTP 响应、异常、错误码、响应长度变化、LLM 置信度或扫描器严重等级都不能单独产生 `Verified`。

### 2.2 所有工具使用统一模型

规则扫描器和外部工具统一输出：

- `ScannerResult`：执行状态、耗时、工具信息、消息和 Finding；
- `Finding`：位置、类别、严重度、描述、证据和元数据。

统一模型使系统可以执行跨扫描器去重、证据合并、风险排序、状态比较和统一报告。

### 2.3 强验证必须可复现

运行验证必须保存：

- 目标启动或构建过程；
- baseline 请求或状态；
- attack 请求或操作；
- Oracle 判定；
- PoC；
- Docker 日志；
- 清理结果。

若构建、启动、Oracle 或清理失败，系统必须保留失败信息并阻止提升为 `Verified`。

### 2.4 高成本能力显式开启

模式不等于工具列表。LLM、CodeQL、Joern、Docker 和自动利用都可能产生时间、资源或费用成本，因此需要显式选择。系统通过 Top-N、轮数、迭代数、搜索深度、超时和软硬预算限制高成本操作。

### 2.5 失败可见、主链可降级

单个工具不可用时记录 `failed` 或 `skipped`，保留原因并继续其他工具。FAISS 不可用时可以退化到 `NullRetriever`；LLM 关闭时使用启发式复核；CodeQL/Joern 不可用时保留规则和轻量数据流；Runtime 不可识别时仍生成静态报告和人工验证建议。

降级不等于成功。任何缺失能力必须出现在工具状态、事件、Agent 轨迹或报告限制中。

## 3. 总体架构

```mermaid
flowchart TB
    USER["用户 / 教师 / 审计人员"] --> SURFACE["Web / CLI / API / Batch"]
    SURFACE --> INPUT["本地目录 / Git URL / Manifest"]
    INPUT --> FETCH["Repository Fetcher"]
    FETCH --> PROFILE["RepositoryProfile"]
    PROFILE --> ORCH["OrchestratorAgent"]

    subgraph RECON["仓库理解"]
        FILES["文件与语言"]
        DEPS["依赖与框架"]
        ENTRY["入口与符号"]
        FLOW["AST / Tree-sitter / 轻量数据流"]
        RUNTIME_META["Runtime 检测"]
    end

    subgraph SCAN["发现层"]
        RULES["RuleBasedScanner"]
        SAST["Semgrep / Bandit / CodeQL / Joern / Gosec"]
        SECRET["Gitleaks / TruffleHog"]
        SCA["OSV / pip-audit / npm / Composer / Trivy / Grype"]
        OTHER["Syft / Nuclei / ESLint / Playwright"]
    end

    subgraph GOVERN["治理与证据"]
        FILTER["Filter / Dedup / Triage"]
        GRAPH["EvidenceGraph"]
        LEDGER["EvidenceLedger"]
        SCHED["CostAwareScheduler"]
        LOOP["EvidenceLoopController"]
        SEARCH["BeamSearchVerifier / MCTSVerifier"]
    end

    subgraph INTELLIGENCE["知识与复核"]
        KB["CWE / OWASP / CVE"]
        MEMORY["项目审计记忆"]
        AUDITOR["Auditor"]
        CRITIC["Critic"]
        JUDGE["Judge"]
    end

    subgraph EXECUTE["安全验证"]
        SAFE["SafeValidationGenerator"]
        PLAN["RuntimeValidationPlanner / ExploitPlanner"]
        DOCKER["RuntimeProbeExecutor"]
        ORACLE["SQL / Command / Path Oracle"]
    end

    subgraph DELIVERY["交付与控制"]
        REPORT["Report Writers"]
        DB["SQLite / JSONL / Checkpoint"]
        TASK["Web Task"]
        CAMPAIGN["Persistent Campaign"]
        FRONT["Frontend / WebSocket"]
    end

    ORCH --> RECON
    RECON --> SCAN
    SCAN --> FILTER
    FILTER --> GRAPH
    GRAPH --> LEDGER
    GRAPH <--> KB
    GRAPH <--> MEMORY
    GRAPH <--> AUDITOR
    AUDITOR --> CRITIC --> JUDGE
    LEDGER --> SCHED --> LOOP
    LOOP <--> SEARCH
    LOOP --> SAFE --> PLAN --> DOCKER --> ORACLE
    GRAPH --> REPORT
    ORACLE --> REPORT
    REPORT --> DB
    TASK --> ORCH
    CAMPAIGN --> TASK
    DB --> FRONT
```

## 4. 分层架构

### 4.1 入口与控制层

入口层包括：

- `cli.py`：命令行；
- `api_fastapi.py`：当前主要 API；
- `frontend.py`：原生 HTML/CSS/JavaScript 控制台；
- `batch.py`：manifest 批量执行；
- `campaign_manager.py`、`campaign_worker.py`：持久化批次；
- `web.py`、`api.py`、`web_dashboard.py`：兼容或较早的服务入口。

入口层只负责请求解析、状态管理、后台执行和结果暴露。真正的审计逻辑集中在统一编排器及其依赖中。

### 4.2 仓库与程序理解层

`repo_fetcher.py` 将本地目录或 Git URL 解析为可访问的本地仓库。`repository.py` 构建 `RepositoryProfile`，包含：

- 根目录；
- 文件列表；
- 语言分布；
- 依赖清单；
- 框架；
- 入口；
- 符号；
- 数据流；
- Runtime 元数据。

`analysis.py` 负责 Python AST 级污点线索，`analysis_ts/` 使用 Tree-sitter 覆盖 JavaScript/TypeScript、PHP、Java、Go、C/C++ 等语言的统一文件加载和语法提取。

仓库分析的目标不是取代 CodeQL/Joern，而是以较低成本提供：

- 扫描器选择依据；
- 路由和入口上下文；
- Finding 附近的程序语义；
- 证据图初始节点；
- Runtime 和验证规划输入。

### 4.3 扫描器层

`scanners/runner.py` 根据用户选择构建扫描器并统一运行。扫描器分为：

1. 内置规则：`scanners/rules.py`；
2. 外部工具：`scanners/external.py`；
3. 程序理解产生的内部数据流证据。

每个外部适配器负责：

- 定位可执行文件；
- 构建安全、可控的命令；
- 设置超时和进程环境；
- 保存执行元数据；
- 解析工具原生 JSON/SARIF；
- 映射为统一 Finding；
- 在失败时返回明确状态。

外部工具并非全部适用于所有语言或目标。`run_scanners()` 根据选择和模式构建实际列表，报告中必须区分：

- 代码中存在适配器；
- 本机能够定位工具；
- 本次目标已成功执行工具。

### 4.4 治理与复核层

`filtering.py` 在工具结果进入复杂推理前完成：

- 排除第三方、生成、缓存和低价值路径；
- 过滤明显质量问题；
- 归并同一位置、同一规则或同一风险家族；
- 合并来自多个扫描器的证据；
- 分配 Triage 层级。

治理层降低重复 Finding 和 LLM 成本，但不能删除原始工具状态。报告仍保存工具级执行信息。

### 4.5 证据层

`evidence.py` 中的 `EvidenceObligationGenerator` 为每条 Finding 建立证据图。不同漏洞类型具有不同义务，例如：

- 输入是否可控；
- 数据是否传播到危险汇；
- 是否存在编码、参数化、权限或路径规范化；
- 入口是否可达；
- 依赖版本是否受影响；
- 是否存在真实运行影响；
- 是否有反驳证据。

证据以 `EvidenceNode` 和 `EvidenceLedgerEntry` 保存。Ledger 项可以来自：

- 内置规则；
- Semgrep/CodeQL/Joern code flow；
- AST 和轻量数据流；
- 依赖或 Secret 工具；
- RAG；
- Auditor/Critic/Judge；
- 安全验证；
- Docker Runtime；
- Oracle。

`CostAwareScheduler` 根据缺口、Finding 类型和成本选择下一步动作。

### 4.6 搜索和迭代层

`evidence_loop.py` 执行证据补全动作并更新图。它负责：

- 选择动作；
- 调用 AST、RAG、LLM 或验证执行器；
- 合并新的 Ledger；
- 记录每轮 reward 和成本；
- 判断收敛；
- 限制最大迭代。

`search.py` 提供：

- `BeamSearchVerifier`：保留若干高价值候选路径；
- `MCTSVerifier`：使用选择、展开、评估和回传探索有限深度路径。

搜索不是漏洞利用搜索，而是“下一步做什么证据动作”的策略搜索。其输出包括动作路径、reward、覆盖率和停止原因。

### 4.7 LLM 多智能体层

`agents/review.py` 提供：

- `HeuristicReviewAgent`；
- `LLMReviewAgent`；
- `MultiAgentLLMReviewAgent`；
- `HeuristicThenLLMReviewAgent`。

`create_review_agent()` 根据开关、profile、轮数、Top-N 和预算构建实际复核器。常见流程为：

```text
全部 Finding
  → 启发式复核
  → 按风险选择 Top-N
  → Auditor
  → Critic
  → Judge
  → 可选附加协作轮次
  → FindingReview
```

LLM 输入包含仓库画像、Finding、附近代码、工具证据和已有验证信息。输出必须经过 JSON 解析、字段归一化和 verdict 标准化。

LLM 不直接执行 shell、Docker 或网络利用。其意见只进入 Review 和 Evidence Ledger。

### 4.8 安全验证与 Runtime 层

`validation/safe.py` 为不同风险生成安全验证脚本、Docker 沙箱或人工步骤。生成验证工件表示“准备完成”，不等于漏洞成立。

`runtime.py` 负责：

- Runtime 检测；
- Dockerfile/compose/run/probe 工件；
- compose 安全检查；
- 项目级互斥锁；
- 构建镜像；
- 启动容器；
- 等待端口和 HTTP 服务；
- 执行普通探测；
- 收集日志；
- 清理受管资源；
- 保存 cleanup record。

系统支持识别 Python、Node、Go 等常见运行方式，也允许项目提供 Dockerfile、compose 或专用适配。

### 4.9 自动利用与 Oracle 层

`exploit_planner.py` 将受支持 Finding 转为 `ExploitPlan`，包括：

- 路由或参数；
- baseline 值；
- attack payload；
- Oracle 类型；
- 预期工件。

`exploit.py` 只允许对回环地址和 AgentAudit 管理的容器执行计划。当前专用 Oracle 位于 `exploit_oracles.py`：

| Oracle | 判据 |
| --- | --- |
| SQL Injection | 结构化 baseline/attack 差分；只有严格计数差分等专用条件可通过 |
| Command Injection | 容器内随机 Canary 被攻击路径触发 |
| Path Traversal | 读取容器内随机 Marker，且内容匹配 |

安全入口、修复版本或 Oracle 不通过时必须保持非 `Verified`。

### 4.10 报告与存储层

`report.py` 生成 JSON、Markdown 和 HTML 所需数据；`html_report.py` 渲染交互式证据报告；`report_pdf.py` 生成中文 PDF；`report_sarif.py` 生成 SARIF。

`storage.py` 使用 SQLite 保存：

- 审计元数据；
- RepositoryProfile；
- Finding；
- ScannerResult；
- Review；
- Validation；
- Evidence Graph/Ledger；
- AgentStep；
- Iteration；
- Search Result；
- 报告路径。

JSON 是字段最完整的机器可读事实来源。HTML 适合筛选和展开证据，Markdown/PDF 适合提交，SARIF 适合 CI。

## 5. 核心数据对象

核心对象定义在 `models.py`：

| 对象 | 作用 |
| --- | --- |
| `SourceFile` | 文件路径、语言和内容摘要 |
| `RepositoryProfile` | 仓库语言、依赖、框架、入口、符号、数据流和 Runtime |
| `Finding` | 统一候选风险 |
| `ScannerResult` | 扫描器执行状态和结果 |
| `FindingReview` | 启发式或 LLM 复核意见 |
| `ValidationResult` | 验证计划或运行验证结果 |
| `ExploitResult` | baseline、attack、Oracle、PoC 和日志 |
| `EvidenceNode` | 单个证据义务 |
| `EvidenceGraph` | Finding 的证据结构和决策 |
| `EvidenceLedgerEntry` | 支持、反驳或未知证据 |
| `AgentStep` | 编排阶段和 Agent 轨迹 |
| `VerificationAction` | 一次候选补证动作 |
| `BudgetConfig` | 迭代和成本限制 |
| `IterationRecord` | 一轮补证的动作、收益和状态 |
| `BeamSearchResult` | Beam/MCTS 路径和 reward |
| `AuditResult` | 单项目完整审计结果 |

对象边界使 CLI、API、批量、持久化批次和报告共用同一套审计语义。

## 6. 单项目审计工作流

```mermaid
sequenceDiagram
    participant U as 用户
    participant C as CLI/API
    participant R as Repository
    participant O as Orchestrator
    participant S as Scanners
    participant E as Evidence
    participant A as Agents
    participant V as Validation/Runtime
    participant P as Report

    U->>C: target + mode + scanners + options
    C->>R: resolve_repository_target()
    R-->>C: local path
    C->>O: audit(path, options)
    O->>R: analyze_repository()
    R-->>O: RepositoryProfile
    O->>S: run_scanners()
    S-->>O: ScannerResult[]
    O->>O: filter / dedup / triage
    O->>A: heuristic and optional LLM review
    A-->>O: FindingReview[]
    O->>E: build graphs and run evidence loop
    E-->>O: Graphs / Ledger / Iterations
    O->>V: safe validation and optional runtime
    V-->>O: Validation / Exploit results
    O-->>C: AuditResult
    C->>P: write_audit_result()
    P-->>U: reports and persisted state
```

### 6.1 状态机

主要编排状态为：

```text
INIT
→ RECON
→ SCANNING
→ REVIEWING
→ EVIDENCE
→ REPORTING
→ COMPLETED
```

阶段迁移写入 AgentStep、事件和 checkpoint。恢复逻辑只恢复已保存状态，不会伪造丢失的外部工具或 Docker 工件。

### 6.2 线性与迭代流程

`OrchestratorAgent` 可以运行：

- 线性流程：扫描、复核、证据建图、验证、报告；
- 迭代流程：对证据缺口执行成本感知补证；
- 搜索流程：Beam 或 MCTS 选择动作路径。

模式控制默认预算和搜索倾向，显式参数控制扫描器、LLM 和 Runtime。

## 7. Web 单项目任务

`POST /api/tasks` 接收 `ScanRequest`。后端：

1. 创建短任务 ID；
2. 在 `reports/api/tasks/<task-id>/` 写入状态；
3. 启动后台线程；
4. 使用 `FileProgress` 写 `events.jsonl`；
5. 调用统一 `OrchestratorAgent`；
6. 写入项目报告；
7. 更新任务摘要和报告路径。

前端通过任务 API 和 WebSocket 展示状态、目标、模式、LLM 开关、消息、报告和事件。

单任务适合临时项目扫描。它依赖当前 API 进程，持久化能力弱于独立批次 Worker。

## 8. 持久化批次

### 8.1 设计目标

持久化批次用于长时间、多目标、共享预算的正式运行。它解决：

- 浏览器关闭后任务继续；
- API 重启后重新发现批次；
- 父任务统一显示多个目标；
- 已完成目标不重复运行；
- 共享预算和费用汇总；
- 当前项目结束后安全暂停；
- 从第一个未完成目标恢复。

### 8.2 组件

| 模块 | 职责 |
| --- | --- |
| `campaign_models.py` | `CampaignState`、`CampaignTargetState`、状态序列化 |
| `campaign_store.py` | 原子状态写入、事件追加和读取、进度事件解析 |
| `campaign_manager.py` | 创建、启动、暂停、恢复、预算上调和进程对账 |
| `campaign_worker.py` | 独立执行 manifest 中的目标 |
| `campaign_metrics.py` | 聚合项目报告、费用、工具和创新指标 |

### 8.3 状态目录

```text
reports/api/campaigns/<campaign-id>/
├── state.json
├── campaign-events.jsonl
├── budget-limits.json
├── llm-campaign-usage.jsonl
├── batch-report.json
├── batch-report.md
├── batch-report.html
└── targets/
    └── <target-slug>/
        ├── audit-report.*
        ├── events.jsonl
        ├── tool-execution/
        ├── validation/
        ├── runtime/
        └── checkpoints/
```

状态文件使用临时文件加原子替换，避免 API 读取半写入 JSON。

### 8.4 启动与恢复

`CampaignManager.start()` 使用当前 Python 解释器启动：

```text
python -m agentaudit campaign-worker
```

Worker 与 API 分离。API 重启后 `reconcile()` 根据 PID 和状态判断：

- Worker 仍存活：重新附着展示；
- 状态为运行中但 PID 消失：标记为中断；
- 用户恢复：从未完成目标继续；
- 已完成目标：跳过且不覆盖报告。

### 8.5 暂停与预算

暂停仅设置 `pause_requested=true`。Worker 完成当前目标并写入原子报告后进入 `paused`，不会在 CodeQL、Joern、Docker 或报告写入中途强制终止。

预算可以运行中上调，但不能下调到当前消费以下。`LLMBudgetLedger` 从共享 JSONL 账本恢复累计调用和费用。

## 9. 进度事件与前端展示

事件来自：

- 批次目标开始、完成或失败；
- Recon；
- 每个 Scanner；
- Filtering/Triage；
- Evidence Graph；
- Evidence Loop；
- RAG；
- Auditor/Critic/Judge；
- Beam/MCTS；
- Runtime/Exploit/Oracle；
- Report；
- Budget。

事件包含时间、来源、阶段、状态、目标、消息和可选详情。`campaign_store.parse_progress_line()` 将项目级进度转为批次统一事件。

FastAPI 暴露：

- `GET /api/tasks`；
- `POST /api/tasks`；
- `GET /api/tasks/{id}/events`；
- `WS /ws/tasks/{id}/progress`；
- `GET /api/campaigns`；
- `POST /api/campaigns`；
- `POST /api/campaigns/{id}/pause`；
- `POST /api/campaigns/{id}/resume`；
- `PATCH /api/campaigns/{id}/budget`；
- `GET /api/campaigns/{id}/events`；
- `WS /ws/campaigns/{id}/progress`；
- 项目和批次报告接口。

前端不重新计算后端状态，只负责展示 API 返回的真实任务、事件、预算和报告。

## 10. 模式、扫描器与资源建议

| 场景 | 推荐模式 | 推荐工具 |
| --- | --- | --- |
| 小项目快速检查 | fast / standard | rules、semgrep、gitleaks、依赖审计 |
| Python Web | standard / deep | rules、semgrep、bandit、pip-audit、codeql |
| JS/TS Web | standard / deep | rules、semgrep、npm-audit、eslint-security、codeql |
| Java | deep / research | rules、semgrep、codeql、joern、依赖工具 |
| Go | deep | rules、semgrep、gosec、osv、codeql |
| C/C++ | deep / research | rules、semgrep、codeql、joern、trivy/grype |
| CI 门禁 | ci | 稳定工具和 SARIF；关闭 LLM/Docker |
| 受控运行验证 | standard / deep | rules + 必要工具 + runtime-execute |

高成本工具应先完成本机健康检查和单项目冒烟，再用于批量任务。

## 11. 漏洞覆盖边界

系统能够发现或复核的风险包括：

- SQL/命令/代码/模板注入；
- 路径遍历和文件读写；
- XSS、SSRF、XXE；
- 不安全反序列化；
- 危险 eval/exec；
- 开放重定向；
- 认证、授权、IDOR、CSRF；
- Secret 泄露；
- 依赖和供应链风险；
- 弱密码学、弱随机；
- 配置和暴露面；
- 内存安全、Race、TOCTOU 等工具候选。

覆盖级别不同：

| 层级 | 含义 |
| --- | --- |
| 规则候选 | 模式命中，需要进一步复核 |
| 工具证据 | 第三方 SAST/SCA/Secrets 结果 |
| 程序证据 | AST、code flow、CPG 或数据流 |
| 复核证据 | 启发式或 LLM 审计意见 |
| 可达证据 | Runtime 或入口可达 |
| 强验证 | 专属 Oracle 通过并保存完整工件 |

当前自动利用重点为 SQL 注入、命令注入和路径遍历。其他类型不应被统一描述为“已自动利用”。

## 12. LLM 配置与安全

LLM 配置由 `config.py` 从 `.env` 或环境变量读取。`llm.py` 使用 OpenAI-compatible Chat Completions 协议，并在请求前咨询 `LLMBudgetLedger`。

后端支持 profile 和角色覆盖：

```text
AGENTAUDIT_LLM_PROFILE
AGENTAUDIT_LLM_AUDITOR_PROFILE
AGENTAUDIT_LLM_CRITIC_PROFILE
AGENTAUDIT_LLM_JUDGE_PROFILE
```

模型、Base URL、API Key、超时、最大输出和 Thinking 也可按角色覆盖。前端只选择已配置项，不保存 API Key。

完整配置见 [LLM 接入说明](llm.md)。

## 13. Docker 安全设计

### 13.1 信任边界

Docker 用于运行不完全可信的目标代码，因此系统：

- 只对明确授权目标执行；
- 优先使用受控 fixture 或固定版本；
- 检查 compose 危险配置；
- 使用独立镜像、容器和网络命名；
- 只允许回环地址；
- 使用 AgentAudit 标签识别资源；
- 限制探测数量和自动利用 Top-N；
- 保存日志和退出码；
- 清理后检查资源是否消失。

### 13.2 禁止配置

项目 compose 存在以下设置时阻止自动运行：

- privileged；
- host network；
- host PID；
- Docker socket；
- host device；
- 危险 capability。

### 13.3 结论规则

- 服务启动成功只代表 Runtime 可用；
- 端口开放只代表可达；
- HTTP 正常返回只代表入口响应；
- 普通 payload 引起错误只代表异常；
- 专属 Oracle 通过才代表强验证。

## 14. 报告阅读方法

推荐顺序：

1. 执行摘要；
2. 仓库画像；
3. Scanner 执行状态；
4. 严重度和 Triage；
5. 单条 Finding；
6. Review；
7. Evidence Graph 与 Ledger；
8. Iteration、Reward 和 Search Path；
9. Validation、Runtime、Exploit 和 Oracle；
10. Rejected、限制和降级说明；
11. LLM 调用与费用；
12. 复现元数据和报告路径。

报告中的 Finding 数量不是“真实漏洞数量”。正式指标需要独立真值集和修复负对照。

## 15. 部署与运行

### 15.1 安装

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[all,dev]"
. .\scripts\activate-tools.ps1
```

### 15.2 Web

```powershell
.\.venv\Scripts\agentaudit.exe api-fastapi `
  --host 127.0.0.1 `
  --port 8766 `
  --workdir .\reports\api
```

### 15.3 CLI

```powershell
.\.venv\Scripts\agentaudit.exe --help
.\.venv\Scripts\agentaudit.exe scan --help
.\.venv\Scripts\agentaudit.exe batch --help
.\.venv\Scripts\agentaudit.exe llm-check --help
```

### 15.4 知识库

```powershell
.\.venv\Scripts\agentaudit.exe knowledge build
.\.venv\Scripts\agentaudit.exe knowledge query "cross-file SQL injection" --top-k 5
```

### 15.5 数据库

```powershell
.\.venv\Scripts\agentaudit.exe db list
.\.venv\Scripts\agentaudit.exe db show <audit-id>
.\.venv\Scripts\agentaudit.exe db findings --severity high
```

## 16. 交付目录

| 路径 | 作用 |
| --- | --- |
| `src/agentaudit/` | 系统源码 |
| `tests/` | 单元、集成、P0、Docker 和批次测试 |
| `scripts/` | 工具激活、实验、版本准备和 baseline 脚本 |
| `data/knowledge/` | CWE、OWASP、CVE 和索引 |
| `targets/` | 目标 manifest |
| `datasets/` | 真值、固定源码和批量数据 |
| `reports/` | Web、验收和运行报告 |
| `experiments/` | 实验协议、运行入口和结果 |
| `runtime/` | 自动利用工件 |
| `tools/` | 本地外部工具 |
| `workspace/` | CodeQL/Joern 等临时工作空间 |

`reports/`、`workspace/`、下载缓存和生成数据不是核心源码。开发者应从 `src/agentaudit/`、`pyproject.toml`、`README.md` 和 [代码阅读指南](code-reading-guide.md) 开始。

## 17. 当前稳定能力与最终实测

系统主体已实现：

- 统一单项目审计；
- 多工具扫描；
- 多语言程序理解；
- 过滤、去重和 Triage；
- Evidence Graph/Ledger；
- 成本感知迭代和有限搜索；
- 可选多智能体复核；
- 安全验证工件；
- Docker Runtime 和三类受控 Oracle；
- 多格式报告和 SQLite；
- Web 单任务；
- 持久化多目标批次；
- 实时事件、暂停、恢复和共享预算。

正式十目标深度扫描 Campaign `deep5-20260716-135012-a307b4` 已完成 10/10、失败 0。最终批次产生 3,012 个候选、3,012 张证据义务图、8,307 条证据台账记录、257 次成本感知动作和 16 次 MCTS 搜索；Auditor/Critic/Judge 共调用 DeepSeek 官方 `deepseek-v4-pro` 499 次，输入 1,088,852 tokens、输出 259,385 tokens，内部计费 ¥4.8223。

工具实测不是全成功：CodeQL 10/10 完成；Joern 6 个完成、4 个按大项目阈值跳过；Semgrep 在 Struts 修复版失败；Gogs 漏洞版 gosec 失败。报告保留这些降级状态，因此“完成 10/10”表示十个审计任务均生成最终报告，不表示每个外部工具在每个目标上成功。

P0 SQL 注入、命令注入和路径遍历正负对照验收为 passed；Deep-5 五个补丁边界 Docker harness 为 5/5 passed。六目标 baseline 的完整结论见 [Baseline 最终实验报告](baseline-experiment-report.md)：DeepAudit 明确命中 1/3 个目标 CVE，AgentAudit-LookSec 为 0/3，Sandyaa 因接口响应格式不兼容记为 N/A。

## 18. 已知边界

- 当前是本地单用户系统，不提供多租户权限隔离；
- 外部工具受安装、语言、构建和超时影响；
- 大型 CodeQL/Joern 任务可能需要项目专用配置；
- 自动 Runtime 不能覆盖所有框架和复杂依赖；
- 只对三类风险提供当前 P0 强 Oracle；
- LLM 结果存在不确定性，只能作为复核证据；
- 正式 Precision/Recall/F1 必须建立 Finding 级可信真值；当前三个目标 CVE 的小样本命中率不能替代完整 Recall；
- 参考系统 baseline 必须统一目标、版本、预算、工具和指标；
- 持久化批次依赖本机、Python 环境、工具和磁盘继续可用；
- Web/API 对本机使用设计，开放到网络前需要额外认证和访问控制。

## 19. 正确的对外表述

可以表述：

> AgentAudit-LookSec 已实现从仓库理解、多工具发现、程序分析、证据义务建模、多智能体复核、成本感知补证、安全运行验证到多格式报告的统一审计链路，并支持可恢复的长时间多目标任务。

不应表述：

- 所有扫描候选都是真实漏洞；
- 所有漏洞类型都已自动利用；
- 所有外部工具在每次任务中都成功运行；
- LLM 判断可以替代运行证据；
- 候选数量或系统自身 verified 数量可以直接作为准确率；
- Sandyaa 兼容性失败证明其检测能力为零；
- 当前六目标实验已经证明自研系统优于所有参考系统。
