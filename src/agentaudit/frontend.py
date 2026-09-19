from __future__ import annotations


def render_frontend() -> str:
    """Return the self-contained local operations console."""

    return r"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AgentAudit 控制台</title>
  <style>
    :root {
      --bg: #f3f5f7; --surface: #fff; --surface-2: #f8fafb; --line: #d8dee4;
      --text: #18212a; --muted: #66727d; --nav: #18252d; --accent: #087f72;
      --accent-2: #0b5f82; --warn: #a35f00; --danger: #b52f3a; --ok: #287a48;
    }
    * { box-sizing: border-box; }
    body { margin: 0; color: var(--text); background: var(--bg); font: 16px/1.55 "Segoe UI", "Microsoft YaHei", sans-serif; }
    button, input, select { font: inherit; }
    button { cursor: pointer; }
    .shell { min-height: 100vh; display: grid; grid-template-columns: 216px minmax(0, 1fr); width: 100%; }
    aside { background: var(--nav); color: #e9f0f3; padding: 22px 16px; }
    .brand { padding: 0 10px 24px; border-bottom: 1px solid #34434b; }
    .brand strong { display: block; font-size: 19px; }
    .brand span { color: #9fb1ba; font-size: 13px; }
    nav { display: grid; gap: 4px; margin-top: 20px; }
    nav button { border: 0; border-radius: 6px; padding: 10px 12px; color: #c9d5da; background: transparent; text-align: left; }
    nav button:hover, nav button.active { background: #263941; color: #fff; }
    .aside-status { margin: 28px 10px 0; padding-top: 16px; border-top: 1px solid #34434b; color: #9fb1ba; font-size: 13px; }
    .dot { display: inline-block; width: 8px; height: 8px; margin-right: 7px; border-radius: 50%; background: var(--warn); }
    .dot.ok { background: #47b879; }
    main { min-width: 0; }
    header { min-height: 66px; display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 12px 26px; background: var(--surface); border-bottom: 1px solid var(--line); }
    h1 { margin: 0; font-size: 22px; letter-spacing: 0; }
    h2 { margin: 0; font-size: 19px; letter-spacing: 0; }
    h3 { margin: 0; font-size: 16px; letter-spacing: 0; }
    .header-meta { color: var(--muted); font-size: 13px; text-align: right; }
    .page { display: none; width: 100%; padding: 20px 20px 32px; max-width: none; margin: 0; }
    .page.active { display: block; }
    .page-title { margin-bottom: 18px; }
    .page-title p { margin: 4px 0 0; color: var(--muted); }
    .panel { background: var(--surface); border: 1px solid var(--line); border-radius: 8px; }
    .panel-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 13px 16px; border-bottom: 1px solid var(--line); background: var(--surface-2); }
    .panel-body { padding: 17px; }
    .scan-layout { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(330px, .75fr); gap: 16px; align-items: start; }
    .form-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
    .field { min-width: 0; }
    .field.full { grid-column: 1 / -1; }
    label { display: block; margin-bottom: 6px; font-size: 13px; font-weight: 650; color: #44515c; }
    input[type="text"], input[type="number"], select { width: 100%; min-height: 38px; border: 1px solid #bdc7cf; border-radius: 6px; padding: 7px 10px; color: var(--text); background: #fff; }
    input:focus, select:focus { outline: 2px solid #b9e4df; border-color: var(--accent); }
    .checks { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 7px; }
    .check { display: flex; align-items: center; gap: 7px; min-height: 36px; padding: 6px 8px; border: 1px solid var(--line); border-radius: 6px; background: #fff; font-size: 13px; }
    .check input { margin: 0; }
    .switch-row { display: flex; flex-wrap: wrap; gap: 12px 18px; }
    .switch-row label { display: flex; align-items: center; gap: 7px; margin: 0; font-weight: 500; }
    .llm-config { display: none; padding-top: 14px; border-top: 1px solid var(--line); }
    .llm-config.open { display: grid; }
    .actions { display: flex; align-items: center; gap: 10px; margin-top: 17px; }
    .primary, .secondary { min-height: 38px; border-radius: 6px; padding: 0 15px; font-weight: 650; }
    .primary { border: 1px solid var(--accent); color: #fff; background: var(--accent); }
    .primary:hover { background: #066d62; }
    .primary:disabled { cursor: wait; opacity: .55; }
    .secondary { border: 1px solid #aeb9c1; color: var(--text); background: #fff; }
    .note { padding: 12px 14px; border-left: 3px solid var(--accent-2); background: #edf6fa; color: #315263; }
    .note.warn { border-color: var(--warn); background: #fff7e9; color: #69460d; }
    .stack { display: grid; gap: 12px; }
    .kv { display: grid; grid-template-columns: 125px minmax(0, 1fr); gap: 8px; padding: 8px 0; border-bottom: 1px solid #edf0f2; }
    .kv:last-child { border: 0; }
    .kv span:first-child { color: var(--muted); }
    .metrics { display: grid; grid-template-columns: repeat(4, minmax(120px, 1fr)); gap: 12px; margin-bottom: 16px; }
    .metric { min-height: 82px; padding: 14px 16px; background: var(--surface); border: 1px solid var(--line); border-radius: 8px; }
    .metric span { color: var(--muted); font-size: 13px; }
    .metric strong { display: block; min-width: 0; margin-top: 3px; font-size: 25px; overflow-wrap: anywhere; }
    .task-layout { display: grid; grid-template-columns: minmax(360px, .9fr) minmax(450px, 1.1fr); gap: 16px; align-items: start; }
    .table-wrap { overflow: auto; }
    table { width: 100%; border-collapse: collapse; }
    th, td { padding: 10px 12px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; white-space: nowrap; }
    th { color: var(--muted); background: var(--surface-2); font-size: 13px; }
    tr.task-row { cursor: pointer; }
    tr.task-row:hover, tr.task-row.active { background: #eef8f6; }
    .badge { display: inline-flex; align-items: center; min-height: 23px; padding: 2px 8px; border-radius: 5px; font-size: 13px; font-weight: 700; background: #e7ebee; color: #4e5a64; }
    .badge.completed, .badge.available, .badge.ok { background: #e1f3e8; color: var(--ok); }
    .badge.running { background: #e1f0f6; color: var(--accent-2); }
    .badge.failed, .badge.missing { background: #f9e3e5; color: var(--danger); }
    .badge.queued { background: #fff0d7; color: var(--warn); }
    .timeline { max-height: 430px; overflow: auto; }
    .event { padding: 10px 0 10px 16px; border-left: 2px solid #b8c4ca; border-bottom: 1px solid #edf0f2; }
    .event strong { display: block; }
    .event p { margin: 3px 0 0; color: var(--muted); overflow-wrap: anywhere; }
    .report-links { display: flex; flex-wrap: wrap; gap: 8px; }
    .report-links a { display: inline-flex; align-items: center; min-height: 34px; padding: 0 11px; border: 1px solid #aeb9c1; border-radius: 6px; color: var(--accent-2); background: #fff; text-decoration: none; }
    .tool-grid { display: grid; grid-template-columns: repeat(4, minmax(180px, 1fr)); gap: 12px; }
    .tool { padding: 13px; border: 1px solid var(--line); border-radius: 7px; background: var(--surface); min-width: 0; }
    .tool-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
    .tool p { margin: 8px 0 0; color: var(--muted); font-size: 13px; overflow-wrap: anywhere; }
    .empty { color: var(--muted); padding: 18px; text-align: center; }
    .message { min-height: 20px; color: var(--muted); }
    .campaign-launch { margin-bottom: 16px; }
    .campaign-summary { display: grid; grid-template-columns: repeat(5, minmax(120px, 1fr)); gap: 10px; margin-top: 14px; }
    .campaign-summary .metric { min-height: 70px; padding: 10px 12px; }
    .campaign-summary .metric strong { font-size: 19px; }
    .innovation-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
    .innovation-card { padding: 13px; border: 1px solid var(--line); border-radius: 7px; background: #fbfcfd; }
    .innovation-card p { margin: 5px 0 0; color: var(--muted); font-size: 13px; }
    .campaign-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
    .campaign-events { max-height: 360px; overflow: auto; }
    .stage { display: inline-flex; margin-left: 7px; padding: 1px 6px; border-radius: 4px; background: #e7eff3; color: #315263; font-size: 11px; }
    @media (max-width: 1050px) { .checks, .tool-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .scan-layout, .task-layout { grid-template-columns: 1fr; } }
    @media (max-width: 1050px) { .campaign-summary, .innovation-grid { grid-template-columns: 1fr 1fr; } }
    @media (max-width: 720px) { .shell { grid-template-columns: 1fr; } aside { padding: 14px; } .brand { padding-bottom: 12px; } nav { grid-template-columns: repeat(5, 1fr); margin-top: 12px; } nav button { text-align: center; padding: 8px 4px; } .aside-status { display: none; } header, .page { padding-left: 15px; padding-right: 15px; } .form-grid, .metrics { grid-template-columns: 1fr; } .checks, .tool-grid { grid-template-columns: 1fr 1fr; } }
  </style>
</head>
<body>
<div class="shell">
  <aside>
    <div class="brand"><strong>AgentAudit</strong><span>Evidence-driven Security Audit</span></div>
    <nav>
      <button class="active" data-page="scan">新建审计</button>
      <button data-page="tasks">任务与报告</button>
      <button data-page="experiments">实验报告</button>
      <button data-page="tools">工具与模型</button>
      <button data-page="knowledge">知识库</button>
    </nav>
    <div class="aside-status"><span class="dot" id="health-dot"></span><span id="health-text">正在连接后端</span></div>
  </aside>
  <main>
    <header><h1 id="page-heading">新建审计</h1><div class="header-meta">本地单用户部署<br><a href="/docs" target="_blank">API 文档</a></div></header>

    <section class="page active" id="page-scan">
      <form class="panel campaign-launch" id="campaign-form">
        <div class="panel-head"><h3>Deep-5 十目标正式深度审计</h3><span class="badge">持久化 Campaign</span></div>
        <div class="panel-body">
          <div class="form-grid">
            <div class="field"><label for="campaign-preset">任务预设</label><select id="campaign-preset"><option value="deep5">Deep-5 漏洞版 / 修复版，共 10 个目标</option></select></div>
            <div class="field"><label for="campaign-profile">统一 LLM 服务商</label><select id="campaign-profile" disabled><option value="deepseek">DeepSeek 官方 API · Auditor / Critic / Judge</option></select></div>
            <div class="field"><label for="campaign-budget-soft">共享软预算 (CNY)</label><input id="campaign-budget-soft" type="number" min="0" step="1" value="40"></div>
            <div class="field"><label for="campaign-budget-hard">共享硬预算 (CNY)</label><input id="campaign-budget-hard" type="number" min="1" step="1" value="50"></div>
            <div class="field full switch-row">
              <label><input id="campaign-use-llm" type="checkbox"> 启用 DeepSeek 付费复核</label>
              <label><input id="campaign-confirm-paid" type="checkbox"> 我确认启动付费批次</label>
              <span class="badge">research + MCTS</span><span class="badge">3 轮 Critic/Judge</span><span class="badge">Top-5</span>
            </div>
          </div>
          <div class="campaign-summary">
            <div class="metric"><span>固定目标</span><strong>10</strong></div>
            <div class="metric"><span>证据迭代</span><strong>5 / finding</strong></div>
            <div class="metric"><span>总证据动作</span><strong>30 / target</strong></div>
            <div class="metric"><span>代码与运行工具</span><strong>CodeQL · Joern · Docker</strong></div>
            <div class="metric"><span>模型协作</span><strong>Auditor → Critic → Judge</strong></div>
          </div>
          <div class="actions"><button class="primary" id="submit-campaign" type="submit">启动十目标 Campaign</button><span class="message" id="campaign-message">LLM 默认关闭；开启后必须勾选付费确认。</span></div>
        </div>
      </form>
      <div class="page-title"><h2>创建安全审计任务</h2><p>工具扫描、证据闭环、可选多智能体复核与 Docker 运行验证。</p></div>
      <div class="scan-layout">
        <form class="panel" id="scan-form">
          <div class="panel-head"><h3>任务配置</h3><span class="badge">LLM 默认关闭</span></div>
          <div class="panel-body">
            <div class="form-grid">
              <div class="field full"><label for="target">本地项目路径或 Git URL</label><input id="target" name="target" type="text" required placeholder="E:\Code\targets\project"></div>
              <div class="field"><label for="mode">审计模式</label><select id="mode" name="mode"><option value="standard">standard</option><option value="fast">fast</option><option value="deep">deep</option><option value="ci">ci</option><option value="research">research</option><option value="manual">manual</option></select></div>
              <div class="field"><label for="llm-top-n">LLM 复核上限</label><input id="llm-top-n" type="number" min="1" max="100" value="20"></div>
              <div class="field full"><label>扫描器</label><div class="checks" id="scanner-checks"></div></div>
              <div class="field full"><label>处理阶段</label><div class="switch-row">
                <label><input id="review" type="checkbox" checked> 规则复核</label>
                <label><input id="validate" type="checkbox" checked> 证据与验证工件</label>
                <label><input id="runtime" type="checkbox"> Docker 运行验证</label>
                <label><input id="llm" type="checkbox"> 多智能体 LLM</label>
              </div></div>
              <div class="field full form-grid llm-config" id="llm-config">
                <div class="field"><label for="llm-profile">模型配置</label><select id="llm-profile"><option value="">按角色配置（推荐）</option><option value="xfyun">讯飞 Coding Plan</option><option value="siliconflow">硅基流动 Qwen</option><option value="deepseek">DeepSeek 官方 API</option></select></div>
                <div class="field"><label for="llm-rounds">协作轮数</label><input id="llm-rounds" type="number" min="1" max="10" value="1"></div>
                <div class="field"><label for="budget-soft">预算软上限 (CNY)</label><input id="budget-soft" type="number" min="0" max="10" step="0.1" value="8"></div>
                <div class="field"><label for="budget-hard">预算硬上限 (CNY)</label><input id="budget-hard" type="number" min="0.1" max="10" step="0.1" value="10"></div>
              </div>
            </div>
            <div class="actions"><button class="primary" id="submit-scan" type="submit">启动审计</button><span class="message" id="scan-message"></span></div>
          </div>
        </form>
        <div class="stack">
          <div class="note"><strong>建议路径</strong><br>先用 standard + rules/Semgrep 跑通，再为高风险项目启用 CodeQL、Joern 与 Docker。多智能体只复核排序后的 Top-N 风险。</div>
          <div class="note warn"><strong>费用边界</strong><br>LLM 默认关闭。启用后单任务硬上限不超过 10 CNY；达到上限后必须停止付费调用并保留工具结果。</div>
          <div class="panel"><div class="panel-head"><h3>当前能力</h3></div><div class="panel-body" id="quick-status"><div class="empty">加载中</div></div></div>
        </div>
      </div>
    </section>

    <section class="page" id="page-tasks">
      <div class="metrics" id="campaign-metrics"></div>
      <div class="task-layout" style="margin-bottom:16px">
        <div class="panel">
          <div class="panel-head"><h3>Deep-5 Campaign</h3><button class="secondary" id="refresh-campaigns">刷新</button></div>
          <div class="table-wrap"><table><thead><tr><th>批次</th><th>状态</th><th>进度</th><th>费用</th></tr></thead><tbody id="campaign-list"></tbody></table></div>
        </div>
        <div class="stack">
          <div class="panel"><div class="panel-head"><h3>批次详情</h3><span id="selected-campaign-id"></span></div><div class="panel-body" id="campaign-detail"><div class="empty">选择一个 Campaign</div></div></div>
          <div class="panel"><div class="panel-head"><h3>三项创新实时证据</h3></div><div class="panel-body">
            <div class="innovation-grid">
              <div class="innovation-card"><strong>证据义务图驱动验证</strong><p id="innovation-evidence">等待 Evidence Graph、覆盖率与裁决数据。</p></div>
              <div class="innovation-card"><strong>成本感知自适应路径</strong><p id="innovation-cost">等待动作成本、跳过/降级与预算数据。</p></div>
              <div class="innovation-card"><strong>复杂候选有限深度搜索</strong><p id="innovation-search">等待 MCTS 深度、Reward 与收敛数据。</p></div>
            </div>
          </div></div>
          <div class="panel"><div class="panel-head"><h3>关键节点事件</h3></div><div class="panel-body campaign-events" id="campaign-events"><div class="empty">暂无事件</div></div></div>
        </div>
      </div>
      <div class="panel" style="margin-bottom:16px"><div class="panel-head"><h3>十个子任务与报告</h3></div><div class="table-wrap"><table><thead><tr><th>目标</th><th>状态</th><th>说明</th><th>结果</th><th>报告</th></tr></thead><tbody id="campaign-child-table"><tr><td colspan="5" class="empty">尚未选择 Campaign</td></tr></tbody></table></div></div>
      <div class="page-title"><h2>任务与报告</h2><p>查看扫描状态、执行事件和可交付报告。</p></div>
      <div class="metrics" id="task-metrics"></div>
      <div class="task-layout">
        <div class="panel"><div class="panel-head"><h3>任务列表</h3><button class="secondary" id="refresh-tasks">刷新</button></div><div class="table-wrap"><table><thead><tr><th>任务</th><th>状态</th><th>模式</th><th>目标</th></tr></thead><tbody id="task-list"></tbody></table></div></div>
        <div class="stack"><div class="panel"><div class="panel-head"><h3>任务详情</h3><span id="selected-task-id"></span></div><div class="panel-body" id="task-detail"><div class="empty">选择一项任务</div></div></div><div class="panel"><div class="panel-head"><h3>执行事件</h3></div><div class="panel-body timeline" id="task-events"><div class="empty">暂无事件</div></div></div></div>
      </div>
    </section>

    <section class="page" id="page-experiments">
      <div class="page-title"><h2>批量实验报告</h2><p>自动发现 experiments/results 下的 CLI 批量运行；打开项目报告可查看证据义务图、工具链路、多智能体裁决和验证路径。</p></div>
      <div class="metrics" id="experiment-metrics"></div>
      <div class="panel"><div class="panel-head"><h3>实验运行</h3><button class="secondary" id="refresh-experiments">刷新</button></div><div class="table-wrap"><table><thead><tr><th>实验</th><th>时间</th><th>项目</th><th>成功 / 失败</th><th>候选</th><th>LLM 调用</th><th>费用 (CNY)</th><th>报告</th></tr></thead><tbody id="experiment-list"><tr><td colspan="8" class="empty">加载中</td></tr></tbody></table></div></div>
    </section>

    <section class="page" id="page-tools"><div class="page-title"><h2>工具与模型</h2><p>只展示配置状态，不回传或显示 API Key。</p></div><div class="panel"><div class="panel-head"><h3>外部扫描器</h3><button class="secondary refresh-system">刷新</button></div><div class="panel-body"><div class="tool-grid" id="tool-grid"></div></div></div><div style="height:16px"></div><div class="panel"><div class="panel-head"><h3>Multi-Agent 模型角色</h3></div><div class="panel-body"><div class="tool-grid" id="role-grid"></div></div></div></section>

    <section class="page" id="page-knowledge"><div class="page-title"><h2>知识库与 RAG</h2><p>CWE、OWASP、CVE 和项目审计记忆的本地索引状态。</p></div><div class="panel"><div class="panel-head"><h3>数据源</h3><button class="secondary refresh-system">刷新</button></div><div class="panel-body"><div class="tool-grid" id="knowledge-grid"></div></div></div></section>
  </main>
</div>
<script>
  const scannerNames = ['rules','semgrep','gitleaks','bandit','osv','pip-audit','codeql','joern','trivy','syft','grype','nuclei','npm-audit','composer-audit','gosec','trufflehog','eslint-security','playwright-prober'];
  let tasks = [], selectedTask = null, pollHandle = null;
  let campaigns = [], selectedCampaign = null, campaignSocket = null, campaignPollHandle = null, campaignEventItems = [];
  const esc = value => String(value ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#039;');
  const scannerChecks = document.getElementById('scanner-checks');
  scannerChecks.innerHTML = scannerNames.map(name => `<label class="check"><input type="checkbox" value="${name}" ${['rules','semgrep'].includes(name) ? 'checked' : ''}> ${name}</label>`).join('');

  document.querySelectorAll('nav button').forEach(button => button.addEventListener('click', () => {
    document.querySelectorAll('nav button').forEach(item => item.classList.toggle('active', item === button));
    document.querySelectorAll('.page').forEach(page => page.classList.toggle('active', page.id === `page-${button.dataset.page}`));
    document.getElementById('page-heading').textContent = button.textContent;
    if (button.dataset.page === 'tasks') { loadCampaigns(); loadTasks(); }
    if (button.dataset.page === 'experiments') loadExperiments();
  }));
  document.getElementById('llm').addEventListener('change', event => document.getElementById('llm-config').classList.toggle('open', event.target.checked));

  async function jsonFetch(url, options) {
    const response = await fetch(url, options);
    if (!response.ok) { let detail = response.statusText; try { detail = (await response.json()).detail || detail; } catch (_) {} throw new Error(detail); }
    return response.json();
  }

  document.getElementById('campaign-form').addEventListener('submit', async event => {
    event.preventDefault();
    const submit = document.getElementById('submit-campaign');
    const message = document.getElementById('campaign-message');
    const useLlm = document.getElementById('campaign-use-llm').checked;
    const confirmPaid = document.getElementById('campaign-confirm-paid').checked;
    const soft = Number(document.getElementById('campaign-budget-soft').value);
    const hard = Number(document.getElementById('campaign-budget-hard').value);
    if (soft > hard) { message.textContent = '共享软预算不能高于硬预算。'; return; }
    if (useLlm && !confirmPaid) { message.textContent = '启用付费 LLM 时必须勾选付费确认。'; return; }
    submit.disabled = true;
    message.textContent = '正在创建持久化 Campaign 并启动独立 Worker...';
    try {
      const response = await fetch('/api/campaigns', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({
          preset: document.getElementById('campaign-preset').value,
          mode: 'research',
          use_llm: useLlm,
          confirm_paid_run: confirmPaid,
          llm_profile: 'deepseek',
          llm_rounds: 3,
          llm_top_n: 5,
          budget_soft_cny: soft,
          budget_hard_cny: hard
        })
      });
      if (!response.ok) { const body = await response.json(); throw new Error(body.detail || response.statusText); }
      const campaign = await response.json();
      selectedCampaign = campaign.campaign_id;
      message.textContent = `Campaign ${campaign.campaign_id} 已启动。`;
      document.querySelector('nav button[data-page="tasks"]').click();
      connectCampaignSocket(campaign.campaign_id);
    } catch (error) {
      message.textContent = `创建失败：${error.message}`;
    } finally {
      submit.disabled = false;
    }
  });

  async function loadCampaigns() {
    try {
      campaigns = (await jsonFetch('/api/campaigns')).campaigns || [];
      renderCampaigns();
      if (selectedCampaign) await loadCampaignDetail(selectedCampaign);
    } catch (error) {
      document.getElementById('campaign-list').innerHTML = `<tr><td colspan="4">${esc(error.message)}</td></tr>`;
    }
  }

  function renderCampaigns() {
    const active = campaigns.filter(item => ['queued','preflight','running','pause_requested'].includes(item.status)).length;
    const completed = campaigns.filter(item => ['completed','completed_with_failures'].includes(item.status)).length;
    const spent = campaigns.reduce((sum, item) => sum + Number(item.budget_spent_cny || 0), 0);
    document.getElementById('campaign-metrics').innerHTML = [
      ['Campaign', campaigns.length],
      ['运行中', active],
      ['已完成', completed],
      ['累计费用', `¥${spent.toFixed(4)}`]
    ].map(([label,value]) => `<div class="metric"><span>${label}</span><strong>${value}</strong></div>`).join('');
    document.getElementById('campaign-list').innerHTML = campaigns.length ? campaigns.map(item =>
      `<tr class="task-row campaign-row ${item.campaign_id === selectedCampaign ? 'active' : ''}" data-id="${esc(item.campaign_id)}"><td>${esc(item.campaign_id)}</td><td><span class="badge ${esc(item.status)}">${esc(item.status)}</span></td><td>${item.completed_targets || 0} / ${item.targets?.length || 0}</td><td>¥${Number(item.budget_spent_cny || 0).toFixed(4)} / ${Number(item.budget_hard_cny || 0).toFixed(0)}</td></tr>`
    ).join('') : '<tr><td colspan="4" class="empty">暂无 Campaign</td></tr>';
    document.querySelectorAll('.campaign-row').forEach(row => row.addEventListener('click', () => selectCampaign(row.dataset.id)));
  }

  async function selectCampaign(campaignId) {
    selectedCampaign = campaignId;
    campaignEventItems = [];
    renderCampaigns();
    await loadCampaignDetail(campaignId);
    connectCampaignSocket(campaignId);
  }

  async function loadCampaignDetail(campaignId) {
    const campaign = await jsonFetch(`/api/campaigns/${campaignId}`);
    const index = campaigns.findIndex(item => item.campaign_id === campaignId);
    if (index >= 0) campaigns[index] = campaign; else campaigns.unshift(campaign);
    document.getElementById('selected-campaign-id').textContent = campaignId;
    const reportLinks = Object.keys(campaign.reports || {}).map(format =>
      `<a href="/api/campaigns/${campaignId}/reports/${format}" target="_blank">${format.toUpperCase()}</a>`
    ).join('');
    document.getElementById('campaign-detail').innerHTML = `
      <div class="kv"><span>状态</span><strong><span class="badge ${esc(campaign.status)}">${esc(campaign.status)}</span></strong></div>
      <div class="kv"><span>当前目标</span><strong>${esc(campaign.current_target || '-')}</strong></div>
      <div class="kv"><span>固定配置</span><strong>research · MCTS · DeepSeek · 3轮 · Top-5</strong></div>
      <div class="kv"><span>进度</span><strong>${campaign.completed_targets || 0} / ${campaign.targets?.length || 0}，失败 ${campaign.failed_targets || 0}</strong></div>
      <div class="kv"><span>共享费用</span><strong>¥${Number(campaign.budget_spent_cny || 0).toFixed(4)} / ¥${Number(campaign.budget_hard_cny || 0).toFixed(2)}</strong></div>
      <div class="kv"><span>消息</span><strong>${esc(campaign.message || '-')}</strong></div>
      <div class="report-links">${reportLinks || '<span class="message">批次报告持续生成中</span>'}</div>
      <div class="campaign-actions">
        <button class="secondary" id="campaign-pause" type="button">目标结束后暂停</button>
        <button class="secondary" id="campaign-resume" type="button">恢复</button>
        <input id="campaign-new-soft" type="number" min="${Number(campaign.budget_soft_cny || 0)}" value="${Number(campaign.budget_soft_cny || 40)}" title="新软预算">
        <input id="campaign-new-hard" type="number" min="${Number(campaign.budget_hard_cny || 0)}" value="${Number(campaign.budget_hard_cny || 50)}" title="新硬预算">
        <button class="secondary" id="campaign-budget-increase" type="button">仅上调预算</button>
      </div>`;
    document.getElementById('campaign-child-table').innerHTML = (campaign.targets || []).map(target => {
      const links = Object.keys(target.reports || {}).map(format =>
        `<a href="/api/campaigns/${campaignId}/targets/${target.slug}/reports/${format}" target="_blank">${format.toUpperCase()}</a>`
      ).join('');
      return `<tr><td>${esc(target.name)}</td><td><span class="badge ${esc(target.status)}">${esc(target.status)}</span></td><td>${esc(target.message || '-')}</td><td>${esc(JSON.stringify(target.summary || {}))}</td><td><div class="report-links">${links || '-'}</div></td></tr>`;
    }).join('');
    document.getElementById('campaign-pause').onclick = async () => { await jsonFetch(`/api/campaigns/${campaignId}/pause`, {method:'POST'}); await loadCampaigns(); };
    document.getElementById('campaign-resume').onclick = async () => { await jsonFetch(`/api/campaigns/${campaignId}/resume`, {method:'POST'}); await loadCampaigns(); connectCampaignSocket(campaignId); };
    document.getElementById('campaign-budget-increase').onclick = async () => {
      await jsonFetch(`/api/campaigns/${campaignId}/budget`, {
        method:'PATCH',
        headers:{'Content-Type':'application/json'},
        body:JSON.stringify({
          budget_soft_cny:Number(document.getElementById('campaign-new-soft').value),
          budget_hard_cny:Number(document.getElementById('campaign-new-hard').value)
        })
      });
      await loadCampaigns();
    };
    renderCampaigns();
  }

  function appendCampaignEvent(event) {
    campaignEventItems.unshift(event);
    campaignEventItems = campaignEventItems.slice(0, 200);
    document.getElementById('campaign-events').innerHTML = campaignEventItems.map(item =>
      `<div class="event"><strong>${esc(item.source || 'system')} · ${esc(item.event || 'message')}<span class="stage">${esc(item.stage || 'SYSTEM')}</span></strong><p>${esc(item.target || '')} ${esc(item.detail || '')}</p></div>`
    ).join('') || '<div class="empty">暂无事件</div>';
    const metrics = event.metrics || {};
    if (event.stage === 'EVIDENCE') document.getElementById('innovation-evidence').textContent = `${event.detail || ''} ${JSON.stringify(metrics)}`;
    if (event.stage === 'BUDGET' || metrics.cost_cny !== undefined) document.getElementById('innovation-cost').textContent = `${event.detail || ''} ${JSON.stringify(metrics)}`;
    if (event.stage === 'SEARCH' || String(event.source || '').toLowerCase() === 'mcts') document.getElementById('innovation-search').textContent = `${event.detail || ''} ${JSON.stringify(metrics)}`;
  }

  function connectCampaignSocket(campaignId) {
    if (campaignSocket) campaignSocket.close();
    if (campaignPollHandle) clearInterval(campaignPollHandle);
    const protocol = location.protocol === 'https:' ? 'wss:' : 'ws:';
    campaignSocket = new WebSocket(`${protocol}//${location.host}/ws/campaigns/${campaignId}/progress`);
    campaignSocket.onmessage = async message => {
      const payload = JSON.parse(message.data);
      if (payload.type === 'event') appendCampaignEvent(payload.event);
      if (payload.type === 'state') await loadCampaignDetail(campaignId);
      if (payload.type === 'done') await loadCampaigns();
    };
    campaignSocket.onclose = () => {
      campaignPollHandle = setInterval(async () => {
        try {
          const payload = await jsonFetch(`/api/campaigns/${campaignId}/events?offset=0`);
          campaignEventItems = [];
          (payload.events || []).forEach(appendCampaignEvent);
          await loadCampaignDetail(campaignId);
          if (!['completed','completed_with_failures','failed','budget_stopped'].includes(payload.campaign.status)) {
            connectCampaignSocket(campaignId);
          }
        } catch (_) {}
      }, 3000);
    };
  }

  async function loadSystem() {
    try {
      const [health, status, knowledge] = await Promise.all([jsonFetch('/api/health'), jsonFetch('/api/tools/status'), jsonFetch('/api/knowledge/status')]);
      document.getElementById('health-dot').classList.add('ok');
      document.getElementById('health-text').textContent = `后端已连接 · ${health.status}`;
      renderSystem(status, knowledge);
    } catch (error) {
      document.getElementById('health-dot').classList.remove('ok');
      document.getElementById('health-text').textContent = '后端连接失败';
    }
  }

  function renderSystem(status, knowledge) {
    const toolEntries = Object.entries(status.tools || {});
    const readyTools = toolEntries.filter(([, value]) => value.available).length;
    const readyRoles = Object.values(status.llm_roles || {}).filter(value => value.ready).length;
    document.getElementById('quick-status').innerHTML = `<div class="kv"><span>外部工具</span><strong>${readyTools} / ${toolEntries.length} 可用</strong></div><div class="kv"><span>模型角色</span><strong>${readyRoles} / 3 就绪</strong></div><div class="kv"><span>RAG 索引</span><strong>${knowledge.index?.exists ? '已建立' : '未建立'}</strong></div><div class="kv"><span>运行模式</span><strong>本地 FastAPI + SQLite</strong></div>`;
    document.getElementById('tool-grid').innerHTML = toolEntries.map(([name, value]) => `<div class="tool"><div class="tool-head"><strong>${esc(name)}</strong><span class="badge ${value.available ? 'available' : 'missing'}">${value.available ? '可用' : '缺失'}</span></div><p>${esc(value.path || value.error || '未找到可执行文件')}</p></div>`).join('');
    document.getElementById('role-grid').innerHTML = Object.entries(status.llm_roles || {}).map(([name, value]) => `<div class="tool"><div class="tool-head"><strong>${esc(name)}</strong><span class="badge ${value.ready ? 'available' : 'missing'}">${value.ready ? '就绪' : '未就绪'}</span></div><p>${esc(value.provider)} · ${esc(value.model)}<br>profile: ${esc(value.profile)}</p></div>`).join('');
    document.getElementById('knowledge-grid').innerHTML = Object.entries(knowledge.sources || {}).map(([name, value]) => `<div class="tool"><div class="tool-head"><strong>${esc(name.toUpperCase())}</strong><span class="badge ${value.available ? 'available' : 'missing'}">${value.available ? '已配置' : '缺失'}</span></div><p>文件数量：${value.file_count || 0}</p></div>`).join('') + `<div class="tool"><div class="tool-head"><strong>FAISS Index</strong><span class="badge ${knowledge.index?.exists ? 'available' : 'missing'}">${knowledge.index?.exists ? '可用' : '未建立'}</span></div><p>${esc(JSON.stringify(knowledge.index?.info || {}))}</p></div>`;
  }

  document.getElementById('scan-form').addEventListener('submit', async event => {
    event.preventDefault();
    const submit = document.getElementById('submit-scan'), message = document.getElementById('scan-message');
    const soft = Number(document.getElementById('budget-soft').value), hard = Number(document.getElementById('budget-hard').value);
    if (soft > hard) { message.textContent = '预算软上限不能高于硬上限。'; return; }
    const body = {
      target: document.getElementById('target').value.trim(), mode: document.getElementById('mode').value,
      scanner_names: [...scannerChecks.querySelectorAll('input:checked')].map(input => input.value),
      review: document.getElementById('review').checked, do_validate: document.getElementById('validate').checked,
      runtime_execute: document.getElementById('runtime').checked, use_llm: document.getElementById('llm').checked,
      llm_profile: document.getElementById('llm-profile').value || null, llm_rounds: Number(document.getElementById('llm-rounds').value),
      llm_top_n: Number(document.getElementById('llm-top-n').value), budget_soft_cny: soft, budget_hard_cny: hard
    };
    submit.disabled = true; message.textContent = '正在创建任务...';
    try {
      const task = await jsonFetch('/api/tasks', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
      selectedTask = task.task_id; message.textContent = `任务 ${task.task_id} 已启动。`;
      document.querySelector('nav button[data-page="tasks"]').click();
    } catch (error) { message.textContent = `创建失败：${error.message}`; }
    finally { submit.disabled = false; }
  });

  async function loadTasks() {
    try { tasks = (await jsonFetch('/api/tasks')).tasks || []; renderTasks(); if (selectedTask) await selectTask(selectedTask); }
    catch (error) { document.getElementById('task-list').innerHTML = `<tr><td colspan="4">加载失败：${esc(error.message)}</td></tr>`; }
  }
  function renderTasks() {
    const counts = status => tasks.filter(task => task.status === status).length;
    document.getElementById('task-metrics').innerHTML = [['任务总数',tasks.length],['运行中',counts('running')],['已完成',counts('completed')],['失败',counts('failed')]].map(([label,value]) => `<div class="metric"><span>${label}</span><strong>${value}</strong></div>`).join('');
    document.getElementById('task-list').innerHTML = tasks.length ? tasks.map(task => `<tr class="task-row ${task.task_id === selectedTask ? 'active' : ''}" data-id="${esc(task.task_id)}"><td>${esc(task.task_id)}</td><td><span class="badge ${esc(task.status)}">${esc(task.status)}</span></td><td>${esc(task.mode)}</td><td title="${esc(task.target)}">${esc(task.target).slice(-38)}</td></tr>`).join('') : '<tr><td colspan="4" class="empty">暂无任务</td></tr>';
    document.querySelectorAll('.task-row').forEach(row => row.addEventListener('click', () => selectTask(row.dataset.id)));
  }
  async function selectTask(taskId) {
    selectedTask = taskId; renderTasks();
    const task = await jsonFetch(`/api/tasks/${taskId}`);
    document.getElementById('selected-task-id').textContent = taskId;
    const reportLinks = Object.keys(task.reports || {}).map(format => `<a href="/api/tasks/${taskId}/report/${format}" target="_blank">${format.toUpperCase()}</a>`).join('');
    document.getElementById('task-detail').innerHTML = `<div class="kv"><span>状态</span><strong><span class="badge ${esc(task.status)}">${esc(task.status)}</span></strong></div><div class="kv"><span>目标</span><strong>${esc(task.target)}</strong></div><div class="kv"><span>模式</span><strong>${esc(task.mode)} · ${task.use_llm ? 'LLM 已启用' : '0 LLM'}</strong></div><div class="kv"><span>消息</span><strong>${esc(task.message || '-')}</strong></div><div class="kv"><span>结果</span><strong>${esc(JSON.stringify(task.summary || {}))}</strong></div><div class="report-links">${reportLinks || '<span class="message">报告尚未生成</span>'}</div>`;
    await loadEvents(taskId);
    if (pollHandle) clearTimeout(pollHandle);
    if (['queued','running'].includes(task.status)) pollHandle = setTimeout(async () => { await loadTasks(); }, 2500);
  }
  async function loadEvents(taskId) {
    try {
      const response = await fetch(`/api/tasks/${taskId}/events`), text = await response.text();
      const events = text.split(/\r?\n/).filter(Boolean).map(line => { try { return JSON.parse(line); } catch (_) { return {detail:line}; } });
      document.getElementById('task-events').innerHTML = events.length ? events.slice().reverse().map(item => `<div class="event"><strong>${esc(item.agent || item.source || 'system')} · ${esc(item.event || item.status || '')}</strong><p>${esc(item.detail || item.message || '')}</p></div>`).join('') : '<div class="empty">暂无事件</div>';
    } catch (error) { document.getElementById('task-events').innerHTML = `<div class="empty">${esc(error.message)}</div>`; }
  }
  async function loadExperiments() {
    const list = document.getElementById('experiment-list');
    try {
      const runs = (await jsonFetch('/api/experiments/runs')).runs || [];
      const totalTargets = runs.reduce((sum, run) => sum + Number(run.total_targets || 0), 0);
      const totalCalls = runs.reduce((sum, run) => sum + Number(run.llm_calls || 0), 0);
      const totalCost = runs.reduce((sum, run) => sum + Number(run.llm_cost_cny || 0), 0);
      document.getElementById('experiment-metrics').innerHTML = [['实验运行',runs.length],['累计项目',totalTargets],['LLM 调用',totalCalls],['累计费用',`¥${totalCost.toFixed(4)}`]].map(([label,value]) => `<div class="metric"><span>${label}</span><strong>${value}</strong></div>`).join('');
      list.innerHTML = runs.length ? runs.map(run => {
        const links = Object.entries(run.reports || {}).map(([format, url]) => `<a href="${esc(url)}" target="_blank">${esc(format.toUpperCase())}</a>`).join(' ');
        return `<tr><td><strong>${esc(run.run_id)}</strong></td><td>${esc(run.generated_at || '-')}</td><td>${run.total_targets || 0}</td><td>${run.scanned_targets || 0} / ${run.failed_targets || 0}</td><td>${run.total_findings || 0}</td><td>${run.llm_calls || 0}</td><td>${Number(run.llm_cost_cny || 0).toFixed(4)}</td><td><div class="report-links">${links || '-'}</div></td></tr>`;
      }).join('') : '<tr><td colspan="8" class="empty">尚未发现批量实验报告。</td></tr>';
    } catch (error) {
      list.innerHTML = `<tr><td colspan="8" class="empty">加载失败：${esc(error.message)}</td></tr>`;
    }
  }
  document.getElementById('refresh-campaigns').addEventListener('click', loadCampaigns);
  document.getElementById('refresh-tasks').addEventListener('click', loadTasks);
  document.getElementById('refresh-experiments').addEventListener('click', loadExperiments);
  document.querySelectorAll('.refresh-system').forEach(button => button.addEventListener('click', loadSystem));
  loadSystem(); loadCampaigns(); loadTasks(); loadExperiments();
</script>
</body>
</html>"""
