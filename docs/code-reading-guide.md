# AgentAudit-LookSec 代码阅读指南

> 目标：帮助第一次接触项目的开发者理解目录内容、核心模块、主要调用链、数据生命周期和扩展位置。  
> 建议：先阅读本文和 `README.md`，再按自己的开发目标选择阅读路线。不要从 `reports/`、`workspace/` 或实验结果目录开始。

## 1. 从哪里开始

推荐的最短阅读顺序：

1. `pyproject.toml`：依赖、可选能力和 CLI 入口；
2. `src/agentaudit/models.py`：系统的数据语言；
3. `src/agentaudit/cli.py`：用户参数如何进入系统；
4. `src/agentaudit/agents/orchestrator.py`：单项目审计主流程；
5. `src/agentaudit/scanners/runner.py`：扫描器如何被组织；
6. `src/agentaudit/evidence.py` 与 `evidence_loop.py`：证据驱动逻辑；
7. `src/agentaudit/report.py`：最终结果如何输出；
8. 再根据兴趣进入 LLM、Docker、批次、前端或具体扫描器。

如果只想理解“系统如何跑起来”，阅读前四项即可。如果需要修改功能，再阅读对应专题。

## 2. 根目录结构

```text
AgentAudit/
├── README.md
├── pyproject.toml
├── .env.example
├── src/
├── tests/
├── docs/
├── scripts/
├── data/
├── datasets/
├── targets/
├── examples/
├── experiments/
├── reports/
├── runtime/
├── tools/
└── workspace/
```

### 2.1 核心源码与配置

| 路径 | 内容 | 阅读优先级 |
| --- | --- | --- |
| `pyproject.toml` | 包信息、依赖、可选依赖、`agentaudit` CLI 入口 | 高 |
| `.env.example` | LLM 和工具相关环境变量模板 | 高 |
| `src/agentaudit/` | 核心 Python 源码 | 最高 |
| `docs/` | 架构、代码、LLM、状态和实验文档 | 高 |
| `tests/` | 行为约束和使用示例 | 高 |

### 2.2 数据、目标和实验

| 路径 | 内容 |
| --- | --- |
| `data/knowledge/` | CWE、OWASP、CVE 原始数据和 FAISS 索引 |
| `datasets/` | ground truth、固定源码版本、批量 manifest 相关数据 |
| `targets/` | 单次或正式批量扫描的目标清单 |
| `examples/` | 最小可运行示例项目 |
| `experiments/` | 实验协议、指标脚本、实验入口和结果 |
| `scripts/` | 工具安装/激活、目标准备、批次和 baseline 辅助脚本 |

### 2.3 运行产物和外部工具

| 路径 | 内容 | 是否核心源码 |
| --- | --- | --- |
| `reports/` | 审计报告、Web 任务、批次状态和验收工件 | 否 |
| `runtime/` | 自动利用 PoC、请求、Oracle 和日志工件 | 否 |
| `workspace/` | CodeQL、Joern CPG 等临时工作空间 | 否 |
| `tools/` | 下载或安装的外部工具 | 否 |
| `.pytest_cache/` | pytest 缓存 | 否 |
| `.semgrep/` | Semgrep 缓存 | 否 |

这些目录可能很大，也可能包含大量自动生成文件。理解代码时应忽略它们；只有排查具体运行或报告问题时再进入。

## 3. 包入口

### 3.1 `src/agentaudit/__main__.py`

支持：

```powershell
python -m agentaudit
```

它最终调用 `cli.main()`。

### 3.2 `pyproject.toml`

定义：

```toml
[project.scripts]
agentaudit = "agentaudit.cli:main"
```

安装项目后，`.venv\Scripts\agentaudit.exe` 也是调用 `cli.main()`。

### 3.3 `src/agentaudit/cli.py`

CLI 的总入口。主要命令包括：

- `scan`：单项目扫描；
- `batch`：manifest 批量扫描；
- `campaign-worker`：持久化批次独立 Worker；
- `runtime-smoke`：Runtime 链路冒烟；
- `llm-check`：LLM 配置和连通性检查；
- `serve`：旧报告服务；
- `api`：旧 API；
- `api-fastapi`：当前主要 Web/API；
- `knowledge build/query`：知识库；
- `db list/show/findings/export`：SQLite 查询。

重点函数：

| 函数 | 作用 |
| --- | --- |
| `build_parser()` | 定义命令和参数 |
| `run_scan()` | 组装单项目依赖并运行审计 |
| `run_batch()` | 调用 `batch.run_batch()` |
| `run_runtime_smoke()` | 直接验证 Runtime |
| `run_llm_check()` | 加载配置并选择是否发真实请求 |
| `main()` | 命令分发 |

## 4. 核心数据模型：`models.py`

理解系统前先理解这些对象。

### 4.1 仓库对象

`SourceFile` 表示源码文件。`RepositoryProfile` 表示一次仓库理解结果，包含语言、依赖、框架、入口、符号、数据流和 Runtime。

### 4.2 扫描对象

`Finding` 是统一候选风险。它不等于漏洞。`ScannerResult` 记录一个扫描器的状态、耗时、消息、版本和 Finding 列表。

### 4.3 复核和验证对象

- `FindingReview`：启发式或 LLM 复核；
- `ValidationResult`：验证计划或运行状态；
- `ExploitResult`：baseline/attack/Oracle/PoC。

### 4.4 证据对象

- `EvidenceNode`：一项需要证明的问题；
- `EvidenceGraph`：一条 Finding 的证据图；
- `EvidenceLedgerEntry`：来自工具、代码、RAG、Agent 或 Runtime 的证据。

### 4.5 编排和搜索对象

- `AgentStep`：阶段轨迹；
- `VerificationAction`：下一步补证动作；
- `BudgetConfig`：迭代与资源限制；
- `IterationRecord`：一次证据循环；
- `BeamSearchResult`：搜索路径与 reward。

### 4.6 总结果

`AuditResult` 是单项目最终聚合对象。报告、SQLite、batch 和 Web 都围绕它工作。

## 5. 单项目 CLI 调用链

入口：

```text
agentaudit scan
→ cli.main()
→ cli.run_scan()
```

主要步骤：

```mermaid
flowchart TD
    A["cli.run_scan"] --> B["load_env_file"]
    B --> C["resolve_repository_target"]
    C --> D["load retriever / LLM config / budget"]
    D --> E["create_review_agent"]
    E --> F["OrchestratorAgent"]
    F --> G["audit(target)"]
    G --> H["write_audit_result"]
    H --> I["AuditStorage.save_audit"]
```

`run_scan()` 负责组装：

- 目标路径；
- 输出目录；
- 扫描器列表；
- 模式；
- Review Agent；
- RAG Retriever；
- Budget；
- Runtime 和 Search 选项；
- Progress；
- SQLite。

审计业务本身在 `OrchestratorAgent.audit()` 中。

## 6. 主编排器：`agents/orchestrator.py`

`OrchestratorAgent` 是单项目审计主控制器。

### 6.1 构造参数

构造器接收：

- 扫描器选择；
- Review Agent；
- Retriever；
- Safe Validation；
- Runtime Planner/Executor；
- Evidence 配置；
- Search 配置；
- 进度回调；
- checkpoint；
- LLM 可用状态；
- Budget。

### 6.2 `audit()`

`audit()` 的大致逻辑：

1. `analyze_repository()`；
2. 状态迁移到 RECON；
3. `run_scanners()`；
4. 聚合 Finding；
5. `filter_findings()`、`dedup_findings()`、`assign_triage_tiers()`；
6. 启发式和可选 LLM Review；
7. 构建 Evidence Graph；
8. 根据模式运行线性、迭代或搜索流程；
9. 生成安全验证；
10. 可选 Runtime 和 Exploit；
11. 合并验证状态；
12. 组装 `AuditResult`；
13. 写 checkpoint 和进度事件。

### 6.3 辅助流程

| 方法 | 作用 |
| --- | --- |
| `_run_linear_flow()` | 顺序执行证据与验证 |
| `_run_iterative_flow()` | 运行成本感知证据循环 |
| `_run_search()` | Beam/MCTS |
| `_transition()` | 状态迁移与 AgentStep |
| `_progress()` | 写事件 |
| `_save_checkpoint()` | 保存可恢复状态 |
| `_merge_validations()` | 合并 prepared/reachable/attempted/verified |

阅读编排器时，不需要立即理解每个扫描器内部。先跟随对象在阶段之间如何传递。

## 7. 仓库理解

### 7.1 `repo_fetcher.py`

负责解析：

- 已存在的本地目录；
- Git URL；
- 需要缓存或克隆的仓库目标。

输出始终是本地 `Path`。

### 7.2 `repository.py`

入口是 `analyze_repository(root)`。它依次：

1. 读取 `.agentauditignore`；
2. 枚举源码；
3. 统计语言；
4. 查找依赖文件；
5. 检测框架；
6. 发现入口；
7. 提取符号；
8. 调用数据流分析；
9. 检测 Runtime；
10. 返回 `RepositoryProfile`。

### 7.3 `analysis.py`

面向 Python AST 的轻量污点分析。核心思路：

- 识别用户输入等 source；
- 跟踪简单赋值传播；
- 识别 SQL、命令、文件、模板等 sink；
- 保存 source/sink/argument 摘要。

它是低成本证据，不是完整全程序静态分析。

### 7.4 `analysis_ts/`

| 文件 | 作用 |
| --- | --- |
| `loader.py` | Tree-sitter parser 和语言加载 |
| `extractors.py` | 入口、符号、调用和语法节点提取 |
| `xfile.py` | 跨文件分析辅助 |

此目录用于补充多语言结构信息。

## 8. 扫描器系统

### 8.1 `scanners/runner.py`

`run_scanners()` 是统一入口：

```text
selected names
→ _build_scanners()
→ scanner.scan(profile)
→ ScannerResult
→ tool-execution artifact
```

`Scanner` Protocol 只要求：

```python
scan(profile: RepositoryProfile) -> ScannerResult
```

这是新增扫描器时必须遵守的最小接口。

### 8.2 `scanners/rules.py`

包含：

- `Rule`；
- `RuleBasedScanner`；
- 规则匹配和 Finding ID。

适合添加不依赖外部进程的快速规则。

### 8.3 `scanners/external.py`

这个文件较大，因为集中包含外部工具适配器和解析器。

主要适配器：

- `SemgrepScanner`
- `GitleaksScanner`
- `TruffleHogScanner`
- `BanditScanner`
- `OsvScanner`
- `PipAuditScanner`
- `NpmAuditScanner`
- `ComposerAuditScanner`
- `GosecScanner`
- `ESLintSecurityScanner`
- `CodeQLScanner`
- `JoernScanner`
- `TrivyScanner`
- `SyftScanner`
- `GrypeScanner`
- `NucleiScanner`
- `PlaywrightProber`

典型适配器结构：

```text
scan(profile)
→ resolve executable
→ build command
→ run with timeout
→ load JSON/SARIF
→ parse_*_report()
→ Finding[]
→ ScannerResult
```

新增外部扫描器通常需要：

1. 新增 Scanner 类；
2. 新增报告解析函数；
3. 在 `_build_scanners()` 注册；
4. 在 `scanner_choices()` 暴露；
5. 添加测试；
6. 更新工具状态 API 和文档。

## 9. Finding 治理：`filtering.py`

扫描器输出后依次经过：

```text
filter_findings
→ dedup_findings
→ assign_triage_tiers
→ separate_quality_vs_security
```

主要逻辑：

- `is_excluded_path()`：排除第三方、缓存、构建和生成目录；
- `dedup_key()`：同类 Finding 键；
- `_finding_family()`：跨扫描器风险族；
- `_merge_nearby_cross_scanner_findings()`：相近位置合并；
- `_merge_finding_group()`：合并描述、工具来源和证据；
- `assign_triage_tiers()`：按风险和可信度分层。

如果出现 Finding 数量异常膨胀，首先检查这里和各解析器的路径/规则 ID。

## 10. 复核系统：`agents/review.py`

### 10.1 启发式复核

`HeuristicReviewAgent` 根据类别、严重度、代码片段、文件位置、测试目录和已有证据给出初步 verdict。

### 10.2 单 LLM 复核

`LLMReviewAgent` 构建系统提示和 Finding 上下文，调用 `OpenAICompatibleClient.chat_json()`，解析为 `FindingReview`。

### 10.3 多智能体

`MultiAgentLLMReviewAgent` 运行 Auditor、Critic、Judge，并可执行额外协作轮次。

### 10.4 Top-N 调度

`select_llm_findings()` 只选择风险较高的候选进入真实模型。`HeuristicThenLLMReviewAgent` 保留全量启发式覆盖，同时只对 Top-N 使用付费 LLM。

### 10.5 扩展点

要增加新的 Agent 角色：

1. 定义输入输出责任；
2. 增加 prompt builder；
3. 使用独立 role profile；
4. 解析为已有 Review 或新的明确对象；
5. 将意见写入 Evidence Ledger；
6. 不允许角色直接产生 `Verified`。

## 11. LLM 客户端与配置

### 11.1 `config.py`

`LLMConfig` 包含：

- profile；
- provider；
- base_url；
- api_key；
- model；
- timeout；
- max_tokens；
- temperature；
- enable_thinking；
- thinking_budget。

`load_llm_config()` 读取统一 profile，`load_role_llm_config()` 读取角色覆盖。

### 11.2 `llm.py`

`OpenAICompatibleClient`：

1. 检查配置；
2. 估算预算；
3. 构建 chat completions body；
4. 发 HTTP 请求；
5. 解析 content 和 usage；
6. 记录预算；
7. 返回 `LLMResponse`。

DeepSeek 的 thinking 等差异也在请求体构造中处理。

### 11.3 `budget.py`

`LLMBudgetLedger` 从 JSONL 恢复历史调用，支持：

- `can_afford()`；
- `record_call()`；
- `is_soft_limit_reached()`；
- `is_hard_limit_reached()`；
- `update_limits()`；
- `summary()`。

共享批次使用同一账本，因此重启和恢复不会清零费用。

## 12. 证据义务与循环

### 12.1 `evidence.py`

重点类：

- `EvidenceObligationGenerator`；
- `CostAwareScheduler`。

`build_graph()` 根据类别、Finding、Review、Validation 和 Retriever 构建初始图。`select_action()` 根据未满足义务、动作成本和预期收益决定下一步。

### 12.2 `evidence_loop.py`

`ActionExecutor` 实际执行动作，`EvidenceLoopController.run()` 控制迭代。

可能的动作包括：

- AST；
- 数据流；
- 代码上下文；
- RAG；
- LLM Review；
- Safe Validation；
- Runtime；
- Tool；
- Search。

每轮形成 `IterationRecord`，包含动作、前后覆盖率、reward、费用和停止状态。

### 12.3 `search.py`

`BeamSearchVerifier` 和 `MCTSVerifier` 将证据动作视为搜索空间。阅读时关注：

- 可用动作如何生成；
- reward 如何计算；
- 什么条件认为收敛；
- 最大深度和候选数如何限制；
- 最佳路径如何写回结果。

## 13. 安全验证和 Docker

### 13.1 `validation/safe.py`

`SafeValidationGenerator` 按 Finding 类型生成：

- 脱敏 Secret 检查；
- SQL 验证脚本；
- 命令注入验证脚本；
- 路径遍历验证脚本；
- 依赖验证；
- 人工验证说明。

这里负责“生成安全工件”，不负责最终漏洞确认。

### 13.2 `runtime.py`

这是项目中最大的模块之一。建议按以下顺序阅读：

1. `detect_runtime()`；
2. `RuntimeValidationPlanner`；
3. `RuntimeProbeExecutor.execute()`；
4. `_execute_unlocked()`；
5. compose 安全检查；
6. Runtime 检测辅助；
7. 端口/HTTP 等待；
8. 清理和 cleanup record。

主要生命周期：

```text
detect
→ write artifacts
→ acquire project lock
→ safety check
→ build
→ start
→ wait
→ health/probe
→ exploit
→ collect logs
→ cleanup
```

### 13.3 `process.py`

封装长时间子进程和进程树终止。CodeQL、Joern、Java 和 Docker 超时处理应优先查看这里。

## 14. 自动利用

### 14.1 `exploit_planner.py`

`ExploitPlanner.plan()` 判断 Finding 是否属于受支持类别，并提取路由、参数、baseline 和 payload。

### 14.2 `exploit.py`

`ExploitExecutor.execute_exploits()`：

1. 检查目标 URL；
2. 检查受管容器；
3. 执行 ExploitPlan；
4. 调用专属 Oracle；
5. 保存请求、响应、结果、PoC 和日志；
6. 返回 `ExploitResult`。

### 14.3 `exploit_oracles.py`

- `SQLInjectionOracle`
- `CommandInjectionOracle`
- `PathTraversalOracle`

新增 Oracle 时需要：

1. 在 `ExploitPlanner` 产生明确计划；
2. 继承或实现 `BaseOracle`；
3. 使用确定性成功判据；
4. 保证安全正负对照；
5. 在 `ExploitExecutor._create_oracle()` 注册；
6. 保存可复现工件；
7. 增加测试。

## 15. 报告和存储

### 15.1 `report.py`

`write_audit_result()` 是主要入口，负责组织：

- JSON；
- Markdown；
- HTML；
- PDF；
- SARIF；
- 报告路径。

如果新增 `AuditResult` 字段，需要同时检查 JSON、Markdown、HTML、PDF、SARIF 和 SQLite 是否应该暴露。

### 15.2 `html_report.py`

生成交互式单项目 HTML。适合展示：

- 严重度；
- Scanner 状态；
- Finding 详情；
- Evidence Graph/Ledger；
- Review；
- Validation/Exploit；
- Iteration/Search；
- LLM 费用。

### 15.3 `report_pdf.py`

使用 ReportLab 生成中文 PDF，包含字体注册、封面、摘要、工具状态、风险表和 Finding 详情。

### 15.4 `report_sarif.py`

将 Finding 映射为 SARIF，主要用于 CI 和代码平台，不承载完整 Runtime/PoC 语义。

### 15.5 `storage.py`

`AuditStorage` 管理 SQLite：

- 初始化；
- 保存 AuditResult；
- 加载；
- 列表；
- Finding 查询；
- 删除；
- JSON 导出。

## 16. 批量执行

### 16.1 `batch.py`

`load_targets()` 读取 manifest。`run_batch()` 顺序执行多个 `BatchTarget`，每个目标调用与单项目相同的编排器。

关键对象：

- `BatchTarget`
- `BatchTargetResult`
- `BatchRunResult`

关键函数：

- `_run_target()`；
- `_build_batch_result()`；
- `write_batch_reports()`；
- `render_batch_html_from_data()`；
- 预算增量和状态合并辅助。

CLI batch 适合脚本化实验，但它仍由调用进程管理。需要更强恢复和 Web 控制时使用 Campaign。

## 17. 持久化批次代码

### 17.1 `campaign_models.py`

定义父状态和子目标状态。`CampaignState.new_deep5()` 根据固定 manifest 创建十个子目标。

### 17.2 `campaign_store.py`

负责：

- 状态目录；
- `state.json` 原子写入；
- 批次事件追加；
- offset 增量读取；
- 项目进度到批次事件的解析。

### 17.3 `campaign_manager.py`

负责 API 侧控制：

- `create_deep5()`；
- `start()`；
- `request_pause()`；
- `resume()`；
- `increase_budget()`；
- `reconcile()`。

它不执行审计，只管理 Worker 和持久化状态。

### 17.4 `campaign_worker.py`

`run_campaign_worker()` 是独立进程入口。大致逻辑：

```text
load state
→ force approved DeepSeek routing
→ preflight
→ iterate targets
→ skip completed
→ run target through batch/orchestrator path
→ copy reports and update state
→ refresh shared budget
→ honor pause request
→ write campaign reports
```

### 17.5 `campaign_metrics.py`

从各目标 `audit-report.json` 聚合：

- Finding；
- Evidence；
- Iteration；
- Search；
- Scanner；
- LLM；
- 费用；
- 覆盖率和创新指标。

## 18. FastAPI 与前端

### 18.1 `api_fastapi.py`

分为几类：

1. Pydantic 请求/响应模型；
2. Web 单任务状态；
3. 工具与知识库状态；
4. 历史实验发现；
5. Campaign API；
6. Task API；
7. 报告安全读取；
8. WebSocket。

主要路由：

```text
GET    /api/health
GET    /api/tools/status
GET    /api/knowledge/status
GET    /api/config/modes
GET    /api/tasks
POST   /api/tasks
GET    /api/tasks/{id}
GET    /api/tasks/{id}/events
WS     /ws/tasks/{id}/progress
GET    /api/campaigns
POST   /api/campaigns
GET    /api/campaigns/{id}
POST   /api/campaigns/{id}/pause
POST   /api/campaigns/{id}/resume
PATCH  /api/campaigns/{id}/budget
GET    /api/campaigns/{id}/events
WS     /ws/campaigns/{id}/progress
```

报告接口对路径执行 resolve/relative 检查，避免目录穿越。

### 18.2 `frontend.py`

`render_frontend()` 返回单页原生前端。页面包含：

- 新建审计；
- 任务与报告；
- 持久化批次；
- 实验报告；
- 工具与模型；
- 知识库。

前端通过 Fetch 和 WebSocket 获取数据，不维护独立业务状态。修改前端时需要同步检查请求字段和 API Pydantic 模型。

### 18.3 旧入口

- `api.py`：较早 HTTP API；
- `web.py`：报告目录服务；
- `web_dashboard.py`：较早报告仪表盘。

新功能优先放在 FastAPI 和当前 frontend。

## 19. 知识库

`knowledge/`：

| 文件 | 作用 |
| --- | --- |
| `parsers.py` | CWE/OWASP/CVE 解析 |
| `chunker.py` | 文本切块 |
| `faiss_retriever.py` | 向量索引和查询 |
| `retriever.py` | Retriever 接口与 NullRetriever |
| `mapping.py` | 漏洞类别与知识映射 |
| `memory.py` | 项目审计记忆 |

知识库不可用时不应阻止规则和工具扫描。

## 20. 推荐阅读路线

### 20.1 快速理解系统

```text
models.py
→ cli.py
→ orchestrator.py
→ scanners/runner.py
→ report.py
```

### 20.2 后端与 API

```text
api_fastapi.py
→ campaign_manager.py
→ campaign_store.py
→ campaign_worker.py
→ orchestrator.py
```

### 20.3 扫描器开发

```text
models.py
→ scanners/runner.py
→ scanners/rules.py
→ scanners/external.py
→ filtering.py
```

### 20.4 LLM 与 Agent

```text
config.py
→ llm.py
→ budget.py
→ agents/review.py
→ evidence.py
→ evidence_loop.py
```

### 20.5 Docker 与自动利用

```text
repository.py
→ runtime.py
→ validation/safe.py
→ exploit_planner.py
→ exploit.py
→ exploit_oracles.py
```

### 20.6 报告

```text
models.py
→ report.py
→ html_report.py
→ report_pdf.py
→ report_sarif.py
→ storage.py
```

### 20.7 前端

```text
frontend.py
→ api_fastapi.py
→ campaign_models.py
→ campaign_store.py
→ tests/test_frontend_campaign.py
→ tests/test_api_fastapi.py
```

## 21. 常见扩展位置

| 需求 | 主要修改位置 |
| --- | --- |
| 新增内置规则 | `scanners/rules.py` |
| 新增外部扫描器 | `scanners/external.py`、`scanners/runner.py` |
| 新增语言理解 | `repository.py`、`analysis_ts/` |
| 新增 Evidence 义务 | `evidence.py` |
| 新增证据动作 | `evidence_loop.py` |
| 新增搜索策略 | `search.py`、`modes.py` |
| 新增 LLM 供应商 | `config.py`、必要时 `llm.py` |
| 新增 Agent | `agents/review.py` |
| 新增 Runtime | `runtime.py` |
| 新增自动利用类型 | `exploit_planner.py`、`exploit_oracles.py`、`exploit.py` |
| 新增报告字段 | `models.py`、`report.py`、HTML/PDF/SARIF、`storage.py` |
| 新增 API | `api_fastapi.py` |
| 新增页面 | `frontend.py` |
| 修改持久化批次 | `campaign_*`、API、frontend |

## 22. 测试目录如何阅读

测试文件按模块命名，既是回归约束也是使用示例：

- `test_scanner.py`、`test_external_scanners.py`：工具解析；
- `test_repository.py`：仓库画像；
- `test_review_agent.py`、`test_llm_client.py`：LLM/Agent；
- `test_evidence_loop.py`：证据循环；
- `test_validation.py`、`test_p0_*`：验证和 P0 边界；
- `test_docker_exploit_e2e.py`：真实 Docker 正负对照；
- `test_report*.py`：报告；
- `test_storage` 相关逻辑包含在模块测试中；
- `test_api_fastapi.py`、`test_frontend_campaign.py`：Web；
- `test_campaign_*`：持久化批次；
- `test_batch.py`、`test_batch_resume.py`：批量；
- `ground_truth_harnesses/`：固定版本补丁边界。

遇到不理解的函数时，先搜索相应测试，通常能看到最小输入和预期输出。

## 23. 调试思路

### 23.1 没有 Finding

检查：

1. ScannerResult 是 completed、failed 还是 skipped；
2. 工具原始工件；
3. parser 是否识别路径；
4. filtering 是否排除；
5. dedup 是否合并；
6. 目标是否使用正确版本。

### 23.2 Finding 太多

检查：

- 生成目录和 vendor 路径；
- Semgrep/CodeQL rule ID；
- 跨工具 dedup key；
- quality/security 分离；
- 相近行合并。

### 23.3 LLM 未调用

检查：

- `use_llm`；
- profile 是否 ready；
- Top-N 是否有候选；
- Budget 是否达到上限；
- 角色环境变量是否覆盖；
- 事件和 `llm-usage.jsonl`。

### 23.4 Runtime 失败

检查：

- `RepositoryProfile.runtime`；
- 生成 Dockerfile/compose；
- compose 安全检查；
- build/start/health 事件；
- 端口冲突；
- 容器退出码和日志；
- cleanup record。

### 23.5 Campaign 不继续

检查：

- `state.json`；
- `worker_pid`；
- `campaign-events.jsonl`；
- 当前 target 状态；
- pause_requested；
- budget limits；
- Worker Python 环境和工具 PATH。

## 24. 阅读时最重要的边界

1. Finding 是候选，不是最终漏洞。
2. Review 是意见，不是强验证。
3. Evidence Graph 是审计结构，不是调用图本身。
4. Runtime 可达不等于漏洞可利用。
5. Oracle 才负责强验证判据。
6. Batch 和 Campaign 都复用单项目编排器。
7. 前端展示后端状态，不应自行推导安全结论。
8. `reports/` 和 `workspace/` 是运行产物，不是系统设计入口。

