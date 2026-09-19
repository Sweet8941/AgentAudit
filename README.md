# AgentAudit-LookSec

AgentAudit-LookSec 是一个面向开源项目、本地代码仓库和受控安全评测的证据驱动安全审计系统。系统把仓库理解、规则扫描、第三方 SAST/SCA/Secrets 工具、跨文件程序分析、RAG 知识检索、多智能体复核、证据义务规划、安全验证、Docker 运行探测和多格式报告组织为一条可追踪、可恢复、可解释的审计链路。

系统的核心原则不是“扫描器命中即漏洞”，而是：

```text
Repository
  → RepositoryProfile
  → ScannerResult / Finding
  → Filtering / Dedup / Triage
  → EvidenceGraph / EvidenceLedger
  → Review / Search / Validation
  → Candidate / Likely / Rejected / Attempted / Verified
  → JSON / Markdown / HTML / PDF / SARIF / SQLite
```

每条结果首先是候选风险。只有代码位置、数据流、依赖或配置证据、Agent 复核、运行结果和漏洞类型专属 Oracle 等证据逐步闭合后，系统才提升结论。LLM 默认关闭，关闭后仍可完成确定性的仓库分析、扫描、证据建图、验证计划和报告生成。

## 项目定位

AgentAudit-LookSec 当前定位为：

- 本地单用户安全审计与课程设计交付系统；
- 多工具、多语言源码安全分析编排器；
- 证据驱动的候选风险治理与复核系统；
- 可选的 Auditor、Critic、Judge 多智能体审计流程；
- 受控 Docker 运行验证与有限自动利用框架；
- 支持单项目、批量任务和持久化审计批次的 Web/CLI/API 系统。

当前版本不提供互联网多租户 SaaS 所需的账号、租户、权限隔离和密钥托管，也不应被描述为可以对所有漏洞类型执行自动利用。SQL 注入、命令注入和路径遍历具备受控目标上的专属 Oracle；其他风险主要依靠静态证据、程序分析、工具结果、Agent 复核或人工验证。

## 核心设计

### 1. 统一审计模型

所有内部规则和外部工具统一输出 `Finding` 与 `ScannerResult`。系统在统一模型上完成路径过滤、噪声治理、跨工具去重、风险分层、证据聚合和报告生成，避免不同扫描器各自产生无法比较的结果。

### 2. 证据义务图

`EvidenceObligationGenerator` 根据漏洞类别构建 `EvidenceGraph`，将需要证明的问题拆分为来源、传播、危险汇、可达性、防护、运行影响等证据节点。`EvidenceLedgerEntry` 保留证据来源、支持或反驳状态、摘要和追踪信息。

### 3. 成本感知补证

`CostAwareScheduler` 和 `EvidenceLoopController` 根据未满足的证据义务选择后续动作，优先执行低成本 AST、上下文、依赖、RAG 和启发式复核，再按配置使用 CodeQL、Joern、LLM、运行验证或搜索。Beam/MCTS 用于在有限预算内探索补证路径，不允许无限迭代。

### 4. 有边界的多智能体复核

- Auditor：判断候选是否具备实际安全风险；
- Critic：寻找误报、不可达路径、已有防护和证据缺口；
- Judge：综合争议上下文给出最终复核建议。

LLM Agent 只能提供审计意见和证据摘要，不能凭语言结论直接产生 `Verified`。强验证必须由确定性运行工件和漏洞类型专属 Oracle 支持。

### 5. 可恢复的任务与批次

系统支持：

- Web 单项目后台任务；
- CLI 单项目扫描；
- manifest 驱动的 CLI batch；
- 持久化 Deep-5 批次；
- 父批次与子目标状态；
- 独立 Worker 进程；
- 事件 JSONL 和 WebSocket 进度；
- 当前目标结束后暂停；
- 从未完成目标继续；
- 共享 LLM 预算账本和运行中预算上调。

持久化批次不依赖浏览器页面或发起请求的终端一直保持连接。状态、事件、报告和费用账本保存在批次目录中。

## 架构速览

```mermaid
flowchart TB
    U["用户 / Web / CLI / API"] --> ENTRY["任务入口"]
    ENTRY --> TARGET["本地目录 / Git URL / 固定 Manifest"]
    TARGET --> REPO["仓库解析与 RepositoryProfile"]
    REPO --> ORCH["OrchestratorAgent"]

    subgraph DISCOVERY["发现与程序理解"]
        RULES["内置规则"]
        EXTERNAL["Semgrep / CodeQL / Joern / SCA / Secrets"]
        AST["AST / 符号 / 入口 / 轻量数据流"]
    end

    subgraph REASONING["证据与复核"]
        FILTER["过滤 / 去重 / Triage"]
        GRAPH["EvidenceGraph / Ledger"]
        RAG["CWE / OWASP / CVE / 审计记忆"]
        AGENTS["Auditor / Critic / Judge"]
        SEARCH["Cost-aware Loop / Beam / MCTS"]
    end

    subgraph VERIFY["安全验证"]
        SAFE["验证脚本与说明"]
        RUNTIME["Docker build / start / wait / probe"]
        EXPLOIT["Baseline / Attack / Oracle / PoC"]
    end

    subgraph OUTPUT["持久化与交付"]
        REPORT["JSON / Markdown / HTML / PDF / SARIF"]
        STORE["SQLite / JSONL / Checkpoint"]
        UI["任务、批次、事件和报告页面"]
    end

    ORCH --> RULES
    ORCH --> EXTERNAL
    ORCH --> AST
    RULES --> FILTER
    EXTERNAL --> FILTER
    AST --> FILTER
    FILTER --> GRAPH
    GRAPH <--> RAG
    GRAPH <--> AGENTS
    GRAPH <--> SEARCH
    SEARCH --> SAFE
    SAFE --> RUNTIME
    RUNTIME --> EXPLOIT
    GRAPH --> REPORT
    EXPLOIT --> REPORT
    REPORT --> STORE
    STORE --> UI
```

更完整的分层架构、对象模型、状态机、工具编排和安全边界见 [系统交付与架构说明](docs/system-delivery-guide.md)。

## 主要能力

| 能力 | 说明 |
| --- | --- |
| 仓库解析 | 本地目录或 Git URL；语言、依赖、框架、入口、符号和运行方式画像 |
| 内置规则 | 针对注入、路径、密钥、危险调用、配置、依赖等风险的轻量扫描 |
| 外部扫描器 | Semgrep、Bandit、Gitleaks、TruffleHog、OSV、pip-audit、npm audit、Composer audit、Gosec、ESLint Security、CodeQL、Joern、Trivy、Syft、Grype、Nuclei 等 |
| 程序分析 | Python AST、多语言 Tree-sitter、入口发现、符号提取、轻量调用与数据流 |
| 结果治理 | 排除生成目录和测试噪声、跨工具去重、证据合并、质量问题与安全问题分离 |
| RAG | CWE、OWASP、CVE 和项目审计记忆的本地 FAISS 检索 |
| Multi-Agent | 可选 Auditor、Critic、Judge；支持按角色选择不同 profile 和模型 |
| 证据循环 | Evidence Graph、Ledger、成本调度、迭代停止、Beam/MCTS |
| 安全验证 | 验证脚本、Docker 工件、HTTP 探测、运行日志和人工验证建议 |
| 自动利用 | 受控 SQL 注入、命令注入、路径遍历的 baseline/attack/Oracle/PoC |
| 状态恢复 | 编排 checkpoint、批量 resume、持久化批次 pause/resume |
| 费用治理 | Top-N、轮数、软硬预算、共享 JSONL 账本、按模型和角色汇总 |
| 报告与存储 | JSON、Markdown、HTML、PDF、SARIF、SQLite、批次报告 |
| Web 控制台 | 新建单项目审计、创建固定批次、查看关键节点、预算和报告 |

## 审计模式

| 模式 | 主要用途 | 默认倾向 |
| --- | --- | --- |
| `fast` | 快速摸底和大批量首轮覆盖 | 低成本、较少证据迭代 |
| `standard` | 常规单项目审计 | 证据循环和风险复核 |
| `deep` | 深度程序分析和复杂数据流 | CodeQL/Joern、更多补证 |
| `research` | 实验、成本和搜索路径记录 | 最大迭代、Beam/MCTS、完整轨迹 |
| `ci` | CI 门禁与 SARIF | 稳定、线性、关闭高成本能力 |
| `manual` | 人工控制复杂环境 | 生成计划和工件，保留人工决策 |

模式决定编排策略，不会自动安装工具或无条件启用所有扫描器。未传入 `--scanner` 时，实际默认扫描器为内置 `rules`。LLM 和 Docker 运行验证必须显式开启。

## 环境要求

- Windows 10/11 或兼容的 Python 运行环境；
- Python 3.10+；
- PowerShell 5.1+；
- Docker Desktop：仅运行验证和自动利用需要；
- 可选外部安全工具：Semgrep、Bandit、Gitleaks、CodeQL、Joern 等。

建议在项目内创建虚拟环境：

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[all,dev]"
```

将仓库内已安装工具加入当前 PowerShell：

```powershell
. .\scripts\activate-tools.ps1
```

## 启动 Web 系统

推荐使用 FastAPI 控制台：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command ". .\scripts\activate-tools.ps1; .\.venv\Scripts\agentaudit.exe api-fastapi --host 127.0.0.1 --port 8766 --workdir .\reports\api"
```

打开：

- 控制台：<http://127.0.0.1:8766/>
- OpenAPI：<http://127.0.0.1:8766/docs>
- 健康检查：<http://127.0.0.1:8766/api/health>

Web 控制台包含：

- 新建单项目审计；
- 创建固定 Deep-5 持久化批次；
- 单项目任务与报告；
- 批次父任务、十个子目标和当前阶段；
- Scanner、Evidence、LLM、Search、Runtime 等关键事件；
- LLM 调用、费用和预算状态；
- 暂停、恢复和预算上调；
- 项目报告、批次报告和历史实验报告；
- 工具、模型和知识库配置状态。

API Key 不在前端填写。前端只能选择后端 `.env` 中已配置的 profile、模型和角色路由。

## CLI 快速示例

### 最小规则扫描

```powershell
.\.venv\Scripts\agentaudit.exe scan .\examples\vulnerable-python `
  --out .\reports\demo-rules `
  --scanner rules `
  --mode standard `
  --review `
  --validate
```

### Semgrep 与规则扫描

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command ". .\scripts\activate-tools.ps1; .\.venv\Scripts\agentaudit.exe scan .\examples\vulnerable-python --out .\reports\demo-semgrep --scanner rules --scanner semgrep --mode standard --review --validate"
```

### 深度扫描

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command ". .\scripts\activate-tools.ps1; .\.venv\Scripts\agentaudit.exe scan E:\path\to\project --out .\reports\deep-project --scanner rules --scanner semgrep --scanner codeql --scanner joern --mode deep --review --validate"
```

### LLM 多智能体复核

```powershell
.\.venv\Scripts\agentaudit.exe scan .\examples\vulnerable-python `
  --out .\reports\llm-review `
  --scanner rules `
  --mode deep `
  --review `
  --validate `
  --llm `
  --llm-rounds 1 `
  --llm-top-n 5 `
  --budget-soft 2 `
  --budget-hard 3
```

### Docker 运行验证

只对你有权测试、能够安全启动的目标执行：

```powershell
.\.venv\Scripts\agentaudit.exe scan .\tests\exploitable_projects\python_sqli `
  --out .\reports\runtime-sqli `
  --scanner rules `
  --mode standard `
  --review `
  --validate `
  --runtime-execute `
  --search none
```

### Manifest 批量扫描

```powershell
.\.venv\Scripts\agentaudit.exe batch .\targets\evaluation-demo.json `
  --out .\experiments\results\demo-run `
  --mode standard `
  --scanner rules `
  --scanner semgrep `
  --review `
  --validate
```

完整 CLI、API 和代码调用关系见 [代码阅读指南](docs/code-reading-guide.md)。

## LLM 配置

LLM 默认关闭。真实 API Key 只保存在本机 `.env` 或进程环境变量中，禁止写入 README、报告、任务状态或提交记录。

系统支持：

- 讯飞星辰 Coding Plan；
- DeepSeek 官方 API；
- SiliconFlow；
- 通用 OpenAI-compatible endpoint；
- Auditor、Critic、Judge 分角色 profile 和模型。

配置、安全、预算和角色路由详见 [LLM 接入与多智能体配置](docs/llm.md)。

## 输出目录

单项目输出通常包含：

```text
audit-report.json          完整机器可读结果
audit-report.md            Markdown 交付报告
audit-report.html          交互式证据报告
audit-report.pdf           固化 PDF 报告
report.sarif               CI/SARIF 输出
audit.db                   SQLite 审计记录
events.jsonl               任务或阶段事件
llm-usage.jsonl            LLM 调用和内部预算账本
tool-execution/            外部工具执行元数据与原始工件
validation/                安全验证脚本和说明
runtime/                   Dockerfile、compose、启动和探测工件
runtime/exploit-pocs/      baseline、attack、Oracle、PoC 和日志
checkpoints/               编排状态检查点
```

持久化批次位于 `reports/api/campaigns/<campaign-id>/`，包含父状态、事件、预算限制、共享费用账本、批次报告以及每个子目标的独立报告目录。

## 安全边界

- 只扫描和验证你拥有或明确获授权的项目；
- LLM 不直接决定强验证状态；
- 只有专属 Oracle 成功且工件完整时才能形成 `Verified`；
- HTTP 可达、错误码、异常或长度变化不能单独证明漏洞；
- Docker compose 在执行前检查 privileged、host network/PID、Docker socket、host device 和危险 capability；
- 自动利用只允许回环地址和 AgentAudit 管理的容器；
- 清理逻辑只处理带 AgentAudit 标签且属于当前目标的资源；
- API Key 不进入前端、日志、事件和报告；
- 单工具失败必须记录为 `failed` 或 `skipped`，不能伪装为“未发现漏洞”。

## 文档导航

| 文档 | 用途 |
| --- | --- |
| [系统交付与架构说明](docs/system-delivery-guide.md) | 完整架构、流程、功能、工具、状态、部署和安全边界 |
| [代码阅读指南](docs/code-reading-guide.md) | 目录结构、模块职责、调用链、数据生命周期和扩展入口 |
| [LLM 接入说明](docs/llm.md) | 供应商、模型、角色路由、预算、安全和配置 |
| [当前状态与验收结论](docs/current-status.md) | 稳定能力、最终批次、已验收项和禁止表述 |
| [汇报 PPT 内容与讲稿参考](docs/presentation-reference.md) | 答辩结构、讲稿、截图和常见问题 |
| [实验与结果](docs/evaluation.md) | 20 项实验、十目标深扫和 baseline 最终结论 |
| [Deep-5 版本与真值边界](docs/deep5-ground-truth.md) | 固定漏洞/修复版本、补丁边界和指标门槛 |
| [Baseline 最终实验报告](docs/baseline-experiment-report.md) | 同六目标结果、CVE 匹配、兼容性和限制 |

## 当前状态

系统主体已经稳定，P0 受控自动利用链路和统一审计主流程已有实现、测试与运行工件。正式十目标深度扫描 Campaign `deep5-20260716-135012-a307b4` 已完成 10/10、失败 0；产生 3,012 个候选、3,012 张证据义务图、8,307 条证据台账记录，Auditor/Critic/Judge 共调用 DeepSeek 官方 `deepseek-v4-pro` 499 次，内部计费 ¥4.8223。

六目标 baseline 中，DeepAudit 完成 6/6，并按保守证据规则明确命中 1/3 个目标 CVE；AgentAudit-LookSec 的相同六目标完成 6/6，但三个目标 CVE 均未形成可计分命中；Sandyaa 官方 CLI 因 DeepSeek Anthropic-compatible 响应格式不兼容而 6/6 失败，检测指标记为 N/A。候选数量不是确认漏洞数量，当前没有可支持完整 Precision、Recall 或 F1 的 Finding 级真值集。

当前事实边界和后续更新项以 [当前状态与验收结论](docs/current-status.md) 为准。
