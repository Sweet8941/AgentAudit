from __future__ import annotations

import json
from html import escape
from typing import Any


def render_html_report(report_data: dict[str, Any]) -> str:
    """Render a self-contained, interactive security audit report."""

    payload = json.dumps(report_data, ensure_ascii=False).replace("</", "<\\/")
    repository = report_data.get("repository", {})
    replacements = {
        "__PAYLOAD__": payload,
        "__REPOSITORY__": escape(str(repository.get("root", "Unknown target"))),
        "__GENERATED_AT__": escape(str(report_data.get("generated_at", ""))),
        "__MODE__": escape(str(report_data.get("mode", "standard"))),
    }
    html = _REPORT_TEMPLATE
    for token, value in replacements.items():
        html = html.replace(token, value)
    return html


_REPORT_TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AgentAudit 安全审计报告</title>
  <style>
    :root {
      --bg:#f2f4f6; --surface:#fff; --surface-2:#f8fafb; --line:#d7dee4;
      --text:#17212b; --muted:#687580; --nav:#17242c; --accent:#087d70;
      --critical:#8e2130; --high:#c3412f; --medium:#a56400; --low:#347848;
      --info:#526a7e; --blue:#175f88; --warn:#9b5c00;
    }
    * { box-sizing:border-box; }
    body { margin:0; background:var(--bg); color:var(--text); font:16px/1.6 "Segoe UI","Microsoft YaHei",sans-serif; }
    header { padding:24px 30px 20px; color:#fff; background:var(--nav); border-bottom:4px solid var(--accent); }
    header h1 { margin:0 0 7px; font-size:25px; letter-spacing:0; }
    header p { margin:2px 0; color:#c4d0d6; overflow-wrap:anywhere; }
    main { width:100%; max-width:none; margin:0; padding:20px 22px 36px; }
    h2,h3 { letter-spacing:0; }
    .metrics { display:grid; grid-template-columns:repeat(6,minmax(115px,1fr)); gap:11px; margin-bottom:15px; }
    .metric,.panel { background:var(--surface); border:1px solid var(--line); border-radius:8px; }
    .metric { min-height:80px; padding:13px 15px; }
    .metric span { display:block; color:var(--muted); font-size:13px; }
    .metric strong { display:block; margin-top:3px; font-size:25px; }
    .disclosure { margin-bottom:15px; padding:12px 14px; border-left:3px solid var(--blue); background:#eaf4f8; color:#294e61; }
    .tabs { display:flex; gap:4px; margin-bottom:14px; border-bottom:1px solid var(--line); }
    .tab { min-height:38px; padding:0 14px; border:0; border-bottom:3px solid transparent; background:transparent; color:var(--muted); font-weight:650; cursor:pointer; }
    .tab.active { border-color:var(--accent); color:var(--text); }
    .view { display:none; }
    .view.active { display:block; }
    .toolbar { display:grid; grid-template-columns:minmax(220px,1fr) repeat(3,170px); gap:9px; margin-bottom:13px; }
    input,select { width:100%; min-height:38px; padding:7px 10px; border:1px solid #bdc7cf; border-radius:6px; background:#fff; color:var(--text); font:inherit; }
    .layout { display:grid; grid-template-columns:minmax(340px,.9fr) minmax(500px,1.35fr); gap:15px; align-items:start; }
    .panel-head { display:flex; align-items:center; justify-content:space-between; gap:10px; padding:12px 15px; border-bottom:1px solid var(--line); background:var(--surface-2); }
    .panel-head h2 { margin:0; font-size:17px; }
    .count { color:var(--muted); font-size:13px; }
    .finding-list { max-height:760px; overflow:auto; }
    .finding-row { display:block; width:100%; padding:12px 15px; border:0; border-bottom:1px solid var(--line); background:#fff; color:var(--text); text-align:left; cursor:pointer; }
    .finding-row:hover,.finding-row.active { background:#edf8f6; }
    .finding-title { display:block; margin-bottom:7px; font-weight:700; }
    .meta { display:flex; flex-wrap:wrap; align-items:center; gap:6px; color:var(--muted); font-size:13px; }
    .badge { display:inline-flex; align-items:center; min-height:23px; padding:2px 8px; border-radius:5px; color:#fff; background:var(--info); font-size:12px; font-weight:700; }
    .Critical { background:var(--critical); } .High { background:var(--high); } .Medium { background:var(--medium); } .Low { background:var(--low); } .Info { background:var(--info); }
    .priority { background:#9a2734; } .review { background:#98600b; } .context { background:#536b7c; }
    .decision { color:#274d5d; background:#dcecf2; }
    .detail { padding:17px; min-height:420px; }
    .detail h2 { margin:0 0 13px; font-size:21px; }
    .grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:8px; }
    .field { min-width:0; padding:9px 10px; border:1px solid var(--line); border-radius:6px; background:#fbfcfd; overflow-wrap:anywhere; }
    .field span { display:block; margin-bottom:3px; color:var(--muted); font-size:12px; }
    .section { margin-top:17px; }
    .section h3 { margin:0 0 7px; font-size:16px; }
    .section p { overflow-wrap:anywhere; }
    pre { margin:0; padding:12px; border-radius:6px; color:#edf3f5; background:#1a252c; white-space:pre-wrap; overflow-wrap:anywhere; font:12px/1.55 Consolas,monospace; }
    table { width:100%; border-collapse:collapse; }
    th,td { padding:9px 10px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; overflow-wrap:anywhere; }
    th { color:var(--muted); background:var(--surface-2); font-size:13px; }
    .table-wrap { overflow:auto; }
    ul { margin:6px 0 0; padding-left:19px; }
    .empty { padding:20px; color:var(--muted); text-align:center; }
    .summary-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:15px; }
    .summary-body { padding:15px; }
    .kv { display:grid; grid-template-columns:145px minmax(0,1fr); gap:9px; min-width:0; padding:8px 0; border-bottom:1px solid #edf0f2; }
    .kv:last-child { border:0; } .kv span:first-child { color:var(--muted); }
    .summary-value { display:block; min-width:0; max-width:100%; overflow-wrap:anywhere; word-break:break-word; white-space:normal; }
    .summary-pairs { display:grid; gap:5px; min-width:0; }
    .summary-pair { display:grid; grid-template-columns:minmax(125px,.45fr) minmax(0,1fr); gap:8px; min-width:0; padding:4px 0; }
    .summary-pair span { color:var(--muted); overflow-wrap:anywhere; }
    .summary-pair strong { min-width:0; overflow-wrap:anywhere; word-break:break-word; }
    .evidence-graph { display:flex; align-items:stretch; gap:8px; padding:12px; overflow-x:auto; border:1px solid var(--line); border-radius:7px; background:#f7f9fa; }
    .graph-node { min-width:155px; max-width:220px; padding:10px; border:2px solid #9aa8b2; border-radius:8px; background:#fff; }
    .graph-node strong { display:block; margin-bottom:5px; }
    .graph-node small { display:block; color:var(--muted); overflow-wrap:anywhere; }
    .graph-node.supported { border-color:#2f8b55; background:#eef9f2; }
    .graph-node.refuted { border-color:#bd3543; background:#fff0f1; }
    .graph-node.unknown { border-color:#9aa8b2; background:#f7f8f9; }
    .graph-arrow { display:flex; align-items:center; color:#60727f; font-size:24px; font-weight:700; }
    .status-key { display:flex; flex-wrap:wrap; gap:12px; margin:8px 0; color:var(--muted); font-size:12px; }
    .status-key i { width:10px; height:10px; display:inline-block; margin-right:4px; border-radius:50%; background:#9aa8b2; }
    .status-key .supported { background:#2f8b55; } .status-key .refuted { background:#bd3543; }
    .path-chain { display:flex; flex-wrap:wrap; align-items:center; gap:7px; margin:8px 0; }
    .path-step { padding:7px 9px; border:1px solid #a9bac5; border-radius:6px; background:#f3f8fa; }
    .innovation-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px; margin-bottom:15px; }
    .innovation-card { padding:14px; border:1px solid var(--line); border-top:3px solid var(--accent); border-radius:8px; background:#fff; }
    .innovation-card h3 { margin:0 0 7px; }
    .innovation-card p { margin:4px 0; color:var(--muted); }
    @media(max-width:1050px) { .metrics { grid-template-columns:repeat(3,minmax(0,1fr)); } .toolbar { grid-template-columns:1fr 1fr; } .layout,.summary-grid,.innovation-grid { grid-template-columns:1fr; } }
    @media(max-width:680px) { header,main { padding-left:14px; padding-right:14px; } .metrics,.toolbar,.grid { grid-template-columns:1fr 1fr; } }
    @media print { body { background:#fff; } header { background:#fff; color:#000; border-bottom:2px solid #000; } header p { color:#444; } .tabs,.toolbar,.finding-list { display:none; } .layout { display:block; } .panel { border:0; } .detail { padding:0; } }
  </style>
</head>
<body>
  <header>
    <h1>AgentAudit 安全审计报告</h1>
    <p>目标：__REPOSITORY__</p>
    <p>模式：__MODE__ · 生成时间：__GENERATED_AT__</p>
  </header>
  <main>
    <section class="metrics" id="metrics"></section>
    <div class="disclosure"><strong>结果语义：</strong>扫描器输出首先是候选风险。只有证据义务图、复核结论与运行验证共同支持时，结果才可提升为 Verified 或 Confirmed；Rejected 不应计入有效漏洞。</div>
    <div class="tabs">
      <button class="tab active" data-view="findings">发现与证据</button>
      <button class="tab" data-view="summary">执行摘要</button>
      <button class="tab" data-view="tools">工具执行</button>
      <button class="tab" data-view="agents">审计工作流</button>
    </div>

    <section class="view active" id="view-findings">
      <div class="toolbar">
        <input id="search" type="search" placeholder="搜索标题、类型、文件或扫描器">
        <select id="severity"><option value="">全部严重度</option></select>
        <select id="tier"><option value="">全部处置层级</option><option value="priority">priority</option><option value="review">review</option><option value="context">context</option></select>
        <select id="decision"><option value="">全部证据裁决</option></select>
      </div>
      <div class="layout">
        <div class="panel"><div class="panel-head"><h2>候选风险</h2><span class="count" id="finding-count"></span></div><div class="finding-list" id="finding-list"></div></div>
        <div class="panel"><div class="panel-head"><h2>证据与复核</h2><span class="count" id="selected-id"></span></div><div class="detail" id="detail"></div></div>
      </div>
    </section>
    <section class="view" id="view-summary"><div class="summary-grid" id="summary-grid"></div></section>
    <section class="view" id="view-tools"><div class="panel"><div class="panel-head"><h2>扫描器执行记录</h2><span class="count" id="tool-count"></span></div><div class="table-wrap" id="tool-table"></div></div></section>
    <section class="view" id="view-agents"><div class="innovation-grid" id="innovation-grid"></div><div class="panel"><div class="panel-head"><h2>编排、Multi-Agent 与状态迁移</h2><span class="count" id="agent-count"></span></div><div class="table-wrap" id="agent-table"></div></div></section>
  </main>
  <script id="report-data" type="application/json">__PAYLOAD__</script>
  <script>
    const report = JSON.parse(document.getElementById('report-data').textContent);
    const findings = report.findings || [], summary = report.summary || {}, repo = report.repository || {};
    const reviews = new Map((report.reviews || []).map(x => [x.finding_id,x]));
    const validations = new Map((report.validations || []).map(x => [x.finding_id,x]));
    const graphs = new Map((report.evidence_graphs || []).map(x => [x.finding_id,x]));
    const ledgerByFinding = new Map();
    (report.evidence_ledger || []).forEach(x => ledgerByFinding.set(x.finding_id,[...(ledgerByFinding.get(x.finding_id)||[]),x]));
    const iterationsByFinding = new Map();
    (report.iterations || []).forEach(x => iterationsByFinding.set(x.finding_id,[...(iterationsByFinding.get(x.finding_id)||[]),x]));
    const searches = new Map((report.search_results || []).map(x => [x.finding_id,x]));
    const esc = value => String(value ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#039;');
    const list = values => Array.isArray(values) && values.length ? `<ul>${values.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>` : '<span class="count">无</span>';
    const severityLabels = {'Critical':'严重','High':'高危','Medium':'中危','Low':'低危','Info':'提示'};
    const severityLabel = value => severityLabels[value] || value || '-';
    const summaryValue = value => `<strong class="summary-value">${esc(typeof value === 'object' && value !== null ? JSON.stringify(value) : value ?? '-')}</strong>`;
    const summaryPairs = value => {
      const entries = Object.entries(value || {});
      return entries.length ? `<div class="summary-pairs">${entries.map(([key,item])=>`<div class="summary-pair"><span>${esc(key)}</span>${summaryValue(item)}</div>`).join('')}</div>` : '<span class="count">无</span>';
    };
    let selectedId = findings[0]?.finding_id || null;

    document.querySelectorAll('.tab').forEach(tab => tab.addEventListener('click', () => {
      document.querySelectorAll('.tab').forEach(x => x.classList.toggle('active',x===tab));
      document.querySelectorAll('.view').forEach(x => x.classList.toggle('active',x.id===`view-${tab.dataset.view}`));
    }));

    const confirmed = (summary.confirmed || 0) + (summary.verified || 0);
    const priority = findings.filter(x => x.metadata?.triage_tier === 'priority').length;
    document.getElementById('metrics').innerHTML = [['源码文件',repo.source_file_count||0],['候选风险',findings.length],['Critical / High',(summary.critical||0)+(summary.high||0)],['优先处置',priority],['已验证 / 确认',confirmed],['已排除',summary.rejected||0]].map(([k,v])=>`<div class="metric"><span>${k}</span><strong>${v}</strong></div>`).join('');

    const severityOrder = ['Critical','High','Medium','Low','Info'];
    [...new Set(findings.map(x=>x.severity).filter(Boolean))].sort((a,b)=>severityOrder.indexOf(a)-severityOrder.indexOf(b)).forEach(value => document.getElementById('severity').insertAdjacentHTML('beforeend',`<option value="${esc(value)}">${esc(severityLabel(value))}</option>`));
    [...new Set([...graphs.values()].map(x=>x.decision).filter(Boolean))].sort().forEach(value => document.getElementById('decision').insertAdjacentHTML('beforeend',`<option>${esc(value)}</option>`));

    function filtered() {
      const q=document.getElementById('search').value.trim().toLowerCase(), severity=document.getElementById('severity').value, tier=document.getElementById('tier').value, decision=document.getElementById('decision').value;
      return findings.filter(f => { const g=graphs.get(f.finding_id), hay=[f.title,f.category,f.file_path,f.scanner,g?.decision].join(' ').toLowerCase(); return (!q||hay.includes(q))&&(!severity||f.severity===severity)&&(!tier||f.metadata?.triage_tier===tier)&&(!decision||g?.decision===decision); });
    }
    function renderList() {
      const visible=filtered(); if(!visible.some(x=>x.finding_id===selectedId)) selectedId=visible[0]?.finding_id||null;
      document.getElementById('finding-count').textContent=`${visible.length} / ${findings.length}`;
      document.getElementById('finding-list').innerHTML=visible.length?visible.map(f=>{const g=graphs.get(f.finding_id),tier=f.metadata?.triage_tier||'context';return `<button class="finding-row ${f.finding_id===selectedId?'active':''}" data-id="${esc(f.finding_id)}"><span class="finding-title">${esc(f.title)}</span><span class="meta"><span class="badge ${esc(f.severity)}">${esc(severityLabel(f.severity))}</span><span class="badge ${esc(tier)}">${esc(tier)}</span><span>${esc(f.file_path)}:${f.line}</span><span class="badge decision">${esc(g?.decision||'Candidate')}</span></span></button>`}).join(''):'<div class="empty">当前筛选条件下没有风险。</div>';
      document.querySelectorAll('.finding-row').forEach(row=>row.addEventListener('click',()=>{selectedId=row.dataset.id;renderList();renderDetail();})); renderDetail();
    }
    function renderDetail() {
      const f=findings.find(x=>x.finding_id===selectedId), el=document.getElementById('detail'); document.getElementById('selected-id').textContent=f?.finding_id||'';
      if(!f){el.innerHTML='<div class="empty">请选择一条风险。</div>';return;}
      const g=graphs.get(f.finding_id),r=reviews.get(f.finding_id),v=validations.get(f.finding_id),tier=f.metadata?.triage_tier||'context';
      const nodes=g?.nodes||[], iterationRows=iterationsByFinding.get(f.finding_id)||[], search=searches.get(f.finding_id), ledgerRows=ledgerByFinding.get(f.finding_id)||[];
      const graphHtml=g?`<div class="section"><h3>证据义务图（可视化） · 覆盖率 ${Number(g.coverage||0).toFixed(2)} · ${esc(g.decision)}</h3><div class="status-key"><span><i class="supported"></i>Supported</span><span><i></i>Unknown</span><span><i class="refuted"></i>Refuted</span></div><div class="evidence-graph" id="evidence-graph">${nodes.map((n,index)=>`${index?'<span class="graph-arrow">→</span>':''}<div class="graph-node ${esc(String(n.status||'unknown').toLowerCase())}"><strong>${esc(n.label)}</strong><small>${esc(n.status)} · ${esc(n.source||'尚无生产者')}</small><small>${esc(n.detail||'等待补证据')}</small></div>`).join('')}</div><p><strong>边：</strong>${esc((g.edges||[]).map(edge=>`${edge.from} → ${edge.to}`).join('；')||'无')}</p><p><strong>缺失证据：</strong>${esc((g.missing_nodes||[]).join('；')||'无')}</p></div>`:'';
      const lineage=[{stage:'候选发现',producer:f.scanner,cost:'low',evidence:f.evidence},...ledgerRows.map(x=>({stage:`证据节点: ${x.node_id}`,producer:x.producer,cost:x.cost,evidence:`${x.status} · ${x.evidence}`}))];
      if(r) lineage.push({stage:'独立复核 / 多智能体裁决',producer:r.reviewer,cost:'high',evidence:`${r.verdict} · ${r.rationale}`});
      if(v) lineage.push({stage:'安全验证 / Docker',producer:v.validator,cost:'high',evidence:`${v.status} · ${v.validation_type} · ${v.summary}`});
      const lineageHtml=`<div class="section"><h3>工具 / Agent 证据链</h3><div class="table-wrap"><table><thead><tr><th>阶段</th><th>工具或 Agent</th><th>成本级别</th><th>产出</th></tr></thead><tbody>${lineage.map(x=>`<tr><td>${esc(x.stage)}</td><td>${esc(x.producer||'-')}</td><td>${esc(x.cost||'-')}</td><td>${esc(x.evidence||'-')}</td></tr>`).join('')}</tbody></table></div></div>`;
      const iterationHtml=`<div class="section"><h3>成本感知验证路径</h3>${iterationRows.length?`<div class="table-wrap"><table><thead><tr><th>轮次</th><th>动作</th><th>目标证据</th><th>成本</th><th>覆盖率</th><th>Reward</th><th>说明</th></tr></thead><tbody>${iterationRows.map(x=>`<tr><td>${x.iteration}</td><td>${esc(x.action_type)}</td><td>${esc(x.target_node)}</td><td>${esc(x.estimated_cost||'-')}</td><td>${Number(x.coverage_before||0).toFixed(2)} → ${Number(x.coverage_after||0).toFixed(2)}</td><td>${Number(x.reward||0).toFixed(4)}</td><td>${esc(x.detail)}</td></tr>`).join('')}</tbody></table></div>`:'<p class="count">本候选未发生迭代：可能已收敛、当前模式未启用，或预算未分配。</p>'}</div>`;
      const searchHtml=`<div class="section"><h3>有限深度搜索（Beam / MCTS）</h3>${search?`<p><strong>${search.converged?'已收敛':'未收敛'} · 最佳裁决 ${esc(search.best_decision)} · Reward ${Number(search.best_reward||0).toFixed(4)} · 覆盖率 ${Number(search.best_coverage||0).toFixed(2)}</strong></p><div class="path-chain">${(search.best_path||[]).map((x,index)=>`${index?'<span>→</span>':''}<span class="path-step">${esc(x.action_type)}<br><small>${esc(x.target_node)} · ${esc(x.estimated_cost)}</small></span>`).join('')||'<span class="count">无可执行路径</span>'}</div>`:'<p class="count">未触发搜索。搜索仅面向高危、证据冲突或多路径的复杂候选。</p>'}</div>`;
      el.innerHTML=`<h2>${esc(f.title)}</h2><div class="grid"><div class="field"><span>严重度</span><strong>${esc(severityLabel(f.severity))}</strong></div><div class="field"><span>置信度</span><strong>${esc(f.confidence)}</strong></div><div class="field"><span>处置层级</span><strong>${esc(tier)}</strong></div><div class="field"><span>证据裁决</span><strong>${esc(g?.decision||'Candidate')}</strong></div></div><div class="section"><h3>位置与代码</h3><p>${esc(f.file_path)}:${f.line} · ${esc(f.scanner)}</p><pre>${esc(f.snippet)}</pre></div><div class="section"><h3>扫描证据</h3><p>${esc(f.evidence)}</p><p><strong>修复建议：</strong>${esc(f.recommendation)}</p></div>${graphHtml}${lineageHtml}${iterationHtml}${searchHtml}${r?`<div class="section"><h3>Multi-Agent 复核</h3><p><strong>${esc(r.reviewer)} · ${esc(r.verdict)} · ${esc(r.confidence)}</strong></p><p>${esc(r.rationale)}</p><h3>Auditor → Critic → Judge 证据链</h3>${list(r.evidence_chain)}<h3>验证计划</h3>${list(r.validation_plan)}<h3>误报条件</h3>${list(r.false_positive_notes)}</div>`:''}${v?`<div class="section"><h3>自动验证与 Docker 工件</h3><p><strong>${esc(v.status)} · ${esc(v.validation_type)} · ${esc(v.safety_level)}</strong></p><p>${esc(v.summary)}</p><h3>步骤</h3>${list(v.steps)}<h3>证据</h3>${list(v.evidence)}<h3>工件</h3>${list(v.artifacts)}<h3>限制</h3>${list(v.limitations)}</div>`:''}`;
    }
    ['search','severity','tier','decision'].forEach(id=>document.getElementById(id).addEventListener('input',renderList));

    const filtering=report.filtering_stats||{},budget=report.llm_budget||{};
    document.getElementById('summary-grid').innerHTML=`<div class="panel"><div class="panel-head"><h2>项目与分析范围</h2></div><div class="summary-body"><div class="kv"><span>语言</span>${summaryPairs(repo.languages)}</div><div class="kv"><span>框架</span>${summaryValue((repo.frameworks||[]).join(', ')||'未识别')}</div><div class="kv"><span>入口点</span>${summaryValue((repo.entry_points||[]).length)}</div><div class="kv"><span>符号索引</span>${summaryValue(repo.symbols_count||0)}</div><div class="kv"><span>运行配置</span>${summaryPairs(repo.runtime)}</div></div></div><div class="panel"><div class="panel-head"><h2>质量与费用</h2></div><div class="summary-body"><div class="kv"><span>过滤统计</span>${summaryPairs(filtering)}</div><div class="kv"><span>证据图</span>${summaryValue((report.evidence_graphs||[]).length)}</div><div class="kv"><span>证据账本</span>${summaryValue((report.evidence_ledger||[]).length)}</div><div class="kv"><span>LLM 预算</span>${summaryPairs(budget)}</div><div class="kv"><span>审计记忆命中</span>${summaryValue((report.memory_hits||[]).length)}</div></div></div>`;

    const tools=report.scanner_runs||[]; document.getElementById('tool-count').textContent=`${tools.length} 个工具`;
    document.getElementById('tool-table').innerHTML=tools.length?`<table><thead><tr><th>工具</th><th>状态</th><th>发现</th><th>耗时</th><th>说明</th><th>工件</th></tr></thead><tbody>${tools.map(x=>`<tr><td><strong>${esc(x.name)}</strong></td><td>${esc(x.status)}</td><td>${x.findings_count||0}</td><td>${Number(x.duration_seconds||0).toFixed(2)}s</td><td>${esc(x.message||'-')}</td><td>${esc((x.artifacts||[]).join(', ')||'-')}</td></tr>`).join('')}</tbody></table>`:'<div class="empty">没有工具执行记录。</div>';
    const agents=report.agent_steps||[],transitions=report.transition_log||[],iterations=report.iterations||[],searchResults=report.search_results||[];
    const roles=Object.keys((report.llm_budget||{}).by_role||{});
    document.getElementById('innovation-grid').innerHTML=`<div class="innovation-card"><h3>创新 1 · 证据义务图</h3><p>${(report.evidence_graphs||[]).length} 张图，${(report.evidence_ledger||[]).length} 条可追溯证据。</p></div><div class="innovation-card"><h3>创新 2 · 成本感知路径</h3><p>${iterations.length} 次动作选择；按证据缺口、成本和收益停止或继续。</p></div><div class="innovation-card"><h3>创新 3 · 有限深度搜索</h3><p>${searchResults.length} 个复杂候选触发 Beam/MCTS；未触发不等于未实现。</p><p>LLM 角色：${esc(roles.join(' → ')||'本次未调用')}</p></div>`;
    document.getElementById('agent-count').textContent=`${agents.length} 个步骤 · ${transitions.length} 次状态迁移`;
    const agentRows=agents.map(x=>`<tr><td><strong>${esc(x.agent)}</strong></td><td>${esc(x.action)}</td><td>${esc(x.status)}</td><td>${esc(x.detail)}</td></tr>`).join('');
    const transitionRows=transitions.map(x=>`<tr><td><strong>${esc(x.agent)}</strong></td><td>状态迁移: ${esc(x.from_stage)}</td><td>${esc(x.failure_reason?'failed':'completed')}</td><td>${esc(x.output_summary||'-')} · ${esc(x.timestamp||'')}</td></tr>`).join('');
    document.getElementById('agent-table').innerHTML=(agentRows||transitionRows)?`<table><thead><tr><th>Agent</th><th>动作 / 状态</th><th>结果</th><th>产出</th></tr></thead><tbody>${transitionRows}${agentRows}</tbody></table>`:'<div class="empty">没有 Agent 轨迹。</div>';
    renderList();
  </script>
</body>
</html>"""
